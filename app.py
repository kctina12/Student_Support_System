from functools import wraps

from flask import (
    Flask,
    abort,
    flash,
    redirect,
    render_template,
    request,
    url_for
)
from flask_login import (
    LoginManager,
    current_user,
    login_required,
    login_user,
    logout_user,
)
from sqlalchemy.exc import IntegrityError
from sqlalchemy import or_
from werkzeug.security import check_password_hash, generate_password_hash

from config import Config
from forms import (
    CaseUpdateForm,
    InternalNoteForm,
    LoginForm,
    LogoutForm,
    RegistrationForm,
    StaffCaseForm,
    SupportRequestForm,
)
from models import AuditLog, Category, CaseUpdate, InternalNote, SupportCase, User, db


STAFF_ROLES = {"support_staff", "admin"}


def staff_required(view):
    """Allow only authenticated support staff and administrators."""
    @wraps(view)
    def wrapped(*args, **kwargs):
        if current_user.role not in STAFF_ROLES:
            abort(403)
        return view(*args, **kwargs)

    return wrapped


def student_required(view):
    """Keep student-only pages separate from staff accounts."""
    @wraps(view)
    def wrapped(*args, **kwargs):
        if current_user.role != "student":
            return redirect(url_for("staff_cases"))
        return view(*args, **kwargs)

    return wrapped


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_object(Config)

    if test_config:
        app.config.update(test_config)

    db.init_app(app)


    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = "login"

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    @app.context_processor
    def inject_logout_form():
        return {"logout_form": LogoutForm()}

    @app.errorhandler(403)
    def forbidden(_error):
        return render_template("errors/403.html"), 403

    @app.route("/")
    @login_required
    @student_required
    def home():
        student_cases = SupportCase.query.filter_by(
            student_id=current_user.id
        ).order_by(SupportCase.created_at.desc()).all()
        return render_template("home.html", student_cases=student_cases)

    @app.route("/register", methods=["GET", "POST"])
    def register():
        if current_user.is_authenticated:
            return redirect(url_for("staff_cases" if current_user.role in STAFF_ROLES else "home"))

        form = RegistrationForm()
        if form.validate_on_submit():
            email = form.email.data.strip().lower()
            new_user = User(
                full_name=form.full_name.data.strip(),
                email=email,
                password_hash=generate_password_hash(form.password.data),
                role="student",
            )
            try:
                db.session.add(new_user)
                db.session.commit()
                flash("Your account has been created successfully. Please log in.", "success")
                return redirect(url_for("login"))
            except IntegrityError:
                db.session.rollback()
                flash("This email address is already registered.", "danger")

        return render_template("register.html", form=form)

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if current_user.is_authenticated:
            return redirect(url_for("staff_cases" if current_user.role in STAFF_ROLES else "home"))

        form = LoginForm()
        if form.validate_on_submit():
            email = form.email.data.strip().lower()
            user = User.query.filter_by(email=email).first()
            if user and check_password_hash(user.password_hash, form.password.data):
                login_user(user, remember=form.remember_me.data)
                flash("Login successful. Welcome!", "success")
                return redirect(url_for("staff_cases" if user.role in STAFF_ROLES else "home"))
            flash("Invalid email address or password.", "danger")

        return render_template("login.html", form=form)

    @app.route("/logout", methods=["POST"])
    @login_required
    def logout():
        form = LogoutForm()
        if form.validate_on_submit():
            logout_user()
            flash("You have logged out successfully.", "success")
            return redirect(url_for("login"))
        flash("Invalid logout request.", "danger")
        return redirect(url_for("home"))

   # Staff Case Management Dashboard
    @app.route("/staff/dashboard")
    @login_required
    @staff_required
    def staff_dashboard():
        all_cases = SupportCase.query.order_by(
            SupportCase.created_at.desc()
        ).all()

        return render_template(
            "staff_dashboard.html",
            cases=all_cases
        )

    @app.route("/submit-case", methods=["GET", "POST"])
    @login_required
    @student_required
    def submit_case():
        form = SupportRequestForm()
        if form.validate_on_submit():
            category = Category.query.filter_by(category_name=form.category.data).first()
            if not category:
                flash("Please select a valid support category.", "danger")
                return render_template("submit_case.html", form=form)

            new_case = SupportCase(
                student_id=current_user.id,
                category_id=category.id,
                title=form.title.data.strip(),
                description=form.description.data.strip(),
                status="New",
                priority="Normal",
            )
            db.session.add(new_case)
            db.session.commit()
            flash("Your support request has been submitted successfully.", "success")
            return redirect(url_for("home"))

        return render_template("submit_case.html", form=form)

    @app.route("/staff/cases")
    @login_required
    @staff_required
    def staff_cases():
        search = request.args.get("q", "").strip()
        status_filter = request.args.get("status", "")
        query = SupportCase.query.join(User, SupportCase.student_id == User.id).join(Category)
        if search:
            term = f"%{search}%"
            query = query.filter(or_(
                SupportCase.title.ilike(term),
                SupportCase.description.ilike(term),
                User.full_name.ilike(term),
                Category.category_name.ilike(term),
            ))
        if status_filter in {"New", "In Progress", "Awaiting Student", "Closed"}:
            query = query.filter(SupportCase.status == status_filter)
        cases = query.order_by(
            SupportCase.last_updated_at.desc(), SupportCase.created_at.desc()
        ).all()
        stats = {
            "open": SupportCase.query.filter(SupportCase.status != "Closed").count(),
            "unassigned": SupportCase.query.filter_by(assigned_staff_id=None).filter(
                SupportCase.status != "Closed"
            ).count(),
            "new": SupportCase.query.filter_by(status="New").count(),
            "closed": SupportCase.query.filter_by(status="Closed").count(),
        }
        return render_template(
            "staff_cases.html", cases=cases, stats=stats,
            search=search, status_filter=status_filter,
        )

    def get_staff_case(case_id):
        case = db.session.get(SupportCase, case_id)

        if case is None:
           abort(404)
        return case

    def staff_case_forms(case):
        staff = User.query.filter(User.role.in_(STAFF_ROLES)).order_by(User.full_name).all()
        form = StaffCaseForm()
        form.assigned_staff_id.choices = [(0, "Unassigned")] + [
            (person.id, person.full_name) for person in staff
        ]
        if not form.is_submitted():
            form.assigned_staff_id.data = case.assigned_staff_id or 0
            form.status.data = case.status
        return form, staff

    @app.route("/staff/cases/<int:case_id>")
    @login_required
    @staff_required
    def staff_case_detail(case_id):
        case = get_staff_case(case_id)
        management_form, staff = staff_case_forms(case)
        note_form = InternalNoteForm()
        update_form = CaseUpdateForm()
        return render_template(
            "staff_case_detail.html",
            case=case,
            staff=staff,
            management_form=management_form,
            note_form=note_form,
            update_form=update_form,
        )

    @app.route("/staff/cases/<int:case_id>/manage", methods=["POST"])
    @login_required
    @staff_required
    def manage_case(case_id):
        case = get_staff_case(case_id)
        form, staff = staff_case_forms(case)
        form.assigned_staff_id.choices = [(0, "Unassigned")] + [
            (person.id, person.full_name) for person in staff
        ]
        if form.validate_on_submit():
            assigned_id = form.assigned_staff_id.data
            if assigned_id and not User.query.filter(
                User.id == assigned_id, User.role.in_(STAFF_ROLES)
            ).first():
                flash("Choose a valid support staff member.", "danger")
            else:
                case.assigned_staff_id = assigned_id or None
                old_status = case.status
                case.status = form.status.data
                if old_status != case.status:
                    db.session.add(CaseUpdate(
                        support_case=case,
                        staff=current_user,
                        update_message=f"Status changed from {old_status} to {case.status}.",
                        status=case.status,
                    ))
                db.session.add(AuditLog(
                    user=current_user,
                    action="Updated case assignment or status",
                    entity_type="SupportCase",
                    entity_id=case.id,
                ))
                db.session.commit()
                flash("Case changes saved.", "success")
                return redirect(url_for("staff_case_detail", case_id=case.id))
        else:
            flash("Please choose a valid assignee and status.", "danger")
        return redirect(url_for("staff_case_detail", case_id=case.id))

    @app.route("/my-cases/<int:case_id>")
    @login_required
    @student_required
    def student_case_detail(case_id):
        case = SupportCase.query.filter_by(
            id=case_id,
            student_id=current_user.id
        ).first_or_404()

        return render_template(
            "student_case_detail.html",
            case=case
        )


    @app.route("/staff/cases/<int:case_id>/notes", methods=["POST"])
    @login_required
    @staff_required
    def add_internal_note(case_id):
        case = get_staff_case(case_id)
        form = InternalNoteForm()
        if form.validate_on_submit():
            db.session.add(InternalNote(
                support_case=case,
                staff=current_user,
                note=form.note.data.strip(),
            ))
            db.session.add(AuditLog(
                user=current_user,
                action="Added internal case note",
                entity_type="SupportCase",
                entity_id=case.id,
            ))
            db.session.commit()
            flash("Internal note added.", "success")
        else:
            flash("Enter an internal note before saving.", "danger")
        return redirect(url_for("staff_case_detail", case_id=case.id) + "#internal-notes")

    @app.route("/staff/cases/<int:case_id>/updates", methods=["POST"])
    @login_required
    @staff_required
    def record_case_update(case_id):
        case = get_staff_case(case_id)
        form = CaseUpdateForm()
        if form.validate_on_submit():
            db.session.add(CaseUpdate(
                support_case=case,
                staff=current_user,
                update_message=form.update_message.data.strip(),
                status=case.status,
            ))
            db.session.add(AuditLog(
                user=current_user,
                action="Recorded case update",
                entity_type="SupportCase",
                entity_id=case.id,
            ))
            db.session.commit()
            flash("Case update recorded.", "success")
        else:
            flash("Enter an update before saving.", "danger")
        return redirect(url_for("staff_case_detail", case_id=case.id) + "#case-updates")

    with app.app_context():
        db.create_all()
        categories = [
            ("Wellbeing", "Student wellbeing and mental health support"),
            ("Academic", "Academic advice and learning support"),
            ("Financial", "Financial assistance and money concerns"),
            ("Disability", "Disability and accessibility support"),
            ("Accommodation", "Student housing and accommodation support"),
            ("Other", "Other student support requests"),
        ]
        for name, description in categories:
            if not Category.query.filter_by(category_name=name).first():
                db.session.add(Category(category_name=name, description=description))
        db.session.commit()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)

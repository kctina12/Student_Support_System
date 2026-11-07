from flask import Flask
from config import Config
from models import db, Category


def create_app():
    app = Flask(__name__)

    # Load application configuration
    app.config.from_object(Config)

    # Connect SQLAlchemy to Flask
    db.init_app(app)

    # Home page
    @app.route("/")
    def home():
        return """
        <h1>Student Support Case Management System</h1>
        <p>Welcome to the Student Support Portal.</p>
        <p>Your database connection is being prepared.</p>
        """

    # Create database tables
    with app.app_context():
        db.create_all()

        # Add support categories
        categories = [
            ("Wellbeing", "Student wellbeing and mental health support"),
            ("Academic", "Academic advice and learning support"),
            ("Financial", "Financial assistance and money concerns"),
            ("Disability", "Disability and accessibility support"),
            ("Accommodation", "Student housing and accommodation support")
        ]

        for name, description in categories:
            existing = Category.query.filter_by(
                category_name=name
            ).first()

            if not existing:
                category = Category(
                    category_name=name,
                    description=description
                )
                db.session.add(category)

        db.session.commit()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)

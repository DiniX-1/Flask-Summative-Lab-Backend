from app import app
from models import db, User, Task
from faker import Faker

fake = Faker()

with app.app_context():
    print("Clearing database...")
    db.drop_all()
    db.create_all()

    print("Seeding dummy users...")
    users = []
    for _ in range(3):
        user = User(username=fake.user_name())
        user.set_password("password123")
        db.session.add(user)
        users.append(user)
    db.session.commit()

    print("Seeding dummy tasks linked to users...")
    for user in users:
        for _ in range(7):  # Generates 7 tasks per user to test pagination
            task = Task(
                title=fake.catch_phrase(),
                description=fake.text(max_nb_chars=100),
                completed=fake.boolean(),
                user_id=user.id
            )
            db.session.add(task)
            
    db.session.commit()
    print("Database seeding completed successfully!")
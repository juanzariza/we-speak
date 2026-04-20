from database import SessionLocal
from models import User
db = SessionLocal()
user = db.query(User).filter(User.username == 'anaranbl').first()
if user:
    print('User found:', user.username, user.role, user.documento_numero)
else:
    print('User not found')
db.close()
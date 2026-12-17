from sqlalchemy.orm import scoped_session

from ...db import SessionLocal

from ...libs.crypto import PasslibCrypto
from ...core.admin.entity import AdminEntity
from ...core.admin.factory import AdminFactory
from ...core.admin.repository import AdminRepository
from ...core.admin.serializer import AdminSerializer

session = scoped_session(SessionLocal)

def make_admin_seed():
    try:
        factory = AdminFactory()
        crypto = PasslibCrypto()
        serializer = AdminSerializer(factory=factory)
        repository = AdminRepository(
            session=session,
            factory=factory
        )
        admin = AdminEntity(
            id=None,
            username="admin",
            email="admin@mail.com",
            password=crypto.encrypt("password"),
            created_at=None,
            updated_at=None,
            deleted_at=None
        )

        saved_admin = repository.save(admin)
        print("------------admin created---------------")
        print(serializer.serialize(saved_admin))
    except Exception as e:
        print(e)

make_admin_seed()
session.rollback()
session.close()
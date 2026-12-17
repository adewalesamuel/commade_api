from werkzeug.exceptions import Unauthorized, UnprocessableEntity

from ...libs.abstraction import IStatelessSessionManager, ICryptography
from ...core.admin.abstraction import IAdminRepository
from .abstraction import IAuthService
from .entity import AuthEntity
from .entity import LoginEntity


class AuthService(IAuthService):
    def __init__(
            self, 
            admin_repository: IAdminRepository,
            session_manager: IStatelessSessionManager,
            crypto: ICryptography
    ):
        self.admin_repository = admin_repository
        self.session_manager = session_manager
        self.crypto = crypto

    def login(self, validated: LoginEntity):
        admin = self.admin_repository.get_by_email(
            validated.email or ''
        )

        if (admin is None or 
            self.crypto.is_matching(
                validated.password or '', 
                admin.password or ''
            ) is False
        ): raise UnprocessableEntity('email ou password incorrect')

        token = self.session_manager.create_token(admin)

        return admin, token

    def logout(self, auth: AuthEntity) -> bool:
        return self.session_manager.revoke_token(auth)
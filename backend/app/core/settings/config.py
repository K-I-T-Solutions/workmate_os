"""
WorkmateOS Core Configuration
Lädt Einstellungen aus ../infra/.env (Docker Compose)
"""
from pydantic_settings import BaseSettings, SettingsConfigDict
import os


class Settings(BaseSettings):
    """Application settings loaded from environment"""

    # App Info
    APP_NAME: str = "Workmate OS Backend"
    APP_VERSION: str = "5.0.0"
    ENVIRONMENT: str = "development"

    # Database
    DATABASE_URL: str = "postgresql://workmate:workmate@central_postgres:5432/workmate_os"

    # File Storage
    UPLOAD_DIR: str = os.getenv("UPLOAD_DIR", "/app/uploads")
    ASSETS_DIR: str = os.getenv("ASSETS_DIR", "/app/assets")

    # Storage Backend Configuration
    STORAGE_BACKEND: str = os.getenv("STORAGE_BACKEND", "nextcloud")  # "local" or "nextcloud" or "s3"
    INVOICE_STORAGE_PATH: str = os.getenv("INVOICE_STORAGE_PATH", "workmate/invoices")

    # Nextcloud
    NEXTCLOUD_URL: str = os.getenv("NEXTCLOUD_URL", "https://cloud.kit-it-koblenz.de/remote.php/dav/files/workmate-storage")
    NEXTCLOUD_USER: str = os.getenv("NEXTCLOUD_USER","workmate-storage")
    NEXTCLOUD_PASSWORD: str = os.getenv("NEXTCLOUD_PASSWORD","workmate123!")
    NEXTCLOUD_BASE_PATH: str = os.getenv("NEXTCLOUD_BASE_PATH","")

    # Keycloak OIDC Configuration
    KEYCLOAK_URL: str = os.getenv("KEYCLOAK_URL", "https://login.intern.phudevelopement.xyz")
    KEYCLOAK_INTERNAL_URL: str = os.getenv("KEYCLOAK_INTERNAL_URL", "http://keycloak:8080")
    KEYCLOAK_REALM: str = os.getenv("KEYCLOAK_REALM", "kit")
    KEYCLOAK_CLIENT_ID: str = os.getenv("KEYCLOAK_CLIENT_ID", "workmate-backend")

    @property
    def KEYCLOAK_ISSUER(self) -> str:
        """External issuer URL (must match 'iss' claim in tokens)"""
        return f"{self.KEYCLOAK_URL}/realms/{self.KEYCLOAK_REALM}"

    @property
    def KEYCLOAK_JWKS_URI(self) -> str:
        """Internal JWKS URL (backend-to-keycloak via Docker network)"""
        return f"{self.KEYCLOAK_INTERNAL_URL}/realms/{self.KEYCLOAK_REALM}/protocol/openid-connect/certs"

    @property
    def KEYCLOAK_USERINFO_URI(self) -> str:
        """Internal userinfo URL (backend-to-keycloak via Docker network)"""
        return f"{self.KEYCLOAK_INTERNAL_URL}/realms/{self.KEYCLOAK_REALM}/protocol/openid-connect/userinfo"

    # JWT Authentication
    JWT_SECRET_KEY: str = os.getenv(
        "JWT_SECRET_KEY",
        "CHANGE-THIS-IN-PRODUCTION-USE-RANDOM-256BIT-KEY"  # Fallback for dev
    )
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24 hours

    # SMTP (Ausgehende E-Mails)
    SMTP_HOST: str = os.getenv("SMTP_HOST", "mail.kit-it-koblenz.de")
    SMTP_PORT: int = int(os.getenv("SMTP_PORT", "587"))
    SMTP_USER: str = os.getenv("SMTP_USER", "support@kit-it-koblenz.de")
    SMTP_PASSWORD: str = os.getenv("SMTP_PASSWORD", "")
    SMTP_FROM: str = os.getenv("SMTP_FROM", "support@kit-it-koblenz.de")
    SMTP_FROM_NAME: str = os.getenv("SMTP_FROM_NAME", "K.I.T. Solutions Support")

    # SMTP noreply (für Rechnungsversand)
    NOREPLY_SMTP_USER: str = os.getenv("NOREPLY_SMTP_USER", "noreply@kit-it-koblenz.de")
    NOREPLY_SMTP_PASSWORD: str = os.getenv("NOREPLY_SMTP_PASSWORD", "")
    NOREPLY_SMTP_FROM: str = os.getenv("NOREPLY_SMTP_FROM", "noreply@kit-it-koblenz.de")
    NOREPLY_SMTP_FROM_NAME: str = os.getenv("NOREPLY_SMTP_FROM_NAME", "K.I.T. Solutions")

    # Kundenportal (v5.0) – Magic-Link-Login
    PORTAL_BASE_URL: str = os.getenv("PORTAL_BASE_URL", "https://workmate.kit-it-koblenz.de")
    PORTAL_LINK_TTL_MINUTES: int = int(os.getenv("PORTAL_LINK_TTL_MINUTES", "15"))
    PORTAL_SESSION_HOURS: int = int(os.getenv("PORTAL_SESSION_HOURS", "8"))

    # Bankverbindung auf Rechnungen (PDF, EPC-QR, XRechnung).
    # Kontowechsel nur über .env – kein Code anfassen.
    COMPANY_BANK_IBAN: str = os.getenv("COMPANY_BANK_IBAN", "DE94100110012706471170")
    COMPANY_BANK_BIC: str = os.getenv("COMPANY_BANK_BIC", "NTSBDEB1XX")
    COMPANY_BANK_NAME: str = os.getenv("COMPANY_BANK_NAME", "N26 Bank AG")

    model_config = SettingsConfigDict(
        env_file=".env",  # In Docker: /app/.env
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=True,
    )


settings = Settings()

from sqlalchemy.orm import declarative_base

# Base centralizada para todos los modelos
Base = declarative_base()

# Importar todos los modelos
from .user import User
from .company import Company
from .company_user import CompanyUser
from .project import Project
from .department import Department
from .category import Category
from .team import Team
from .team_member import TeamMember
from .project_member import ProjectMember

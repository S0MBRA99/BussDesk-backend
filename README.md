# 🚀 Guía Completa: FastAPI + SQLAlchemy + MySQL

## 📚 Tabla de Contenidos
1. [Introducción](#introducción)
2. [Requisitos Previos](#requisitos-previos)
3. [Estructura del Proyecto](#estructura-del-proyecto)
4. [Instalación de Dependencias](#paso-1-instalación-de-dependencias)
5. [Estructura de Carpetas](#paso-2-estructura-de-carpetas)
6. [Configuración del Entorno](#paso-3-configuración-del-entorno)
7. [Configuración de la Base de Datos](#paso-4-configuración-de-la-base-de-datos)
8. [Modelos SQLAlchemy](#paso-5-modelos-sqlalchemy)
9. [Schemas Pydantic](#paso-6-schemas-pydantic)
10. [Utilidades de Seguridad](#paso-7-utilidades-de-seguridad)
11. [Servicios (Lógica de Negocio)](#paso-8-servicios-lógica-de-negocio)
12. [Routers (Endpoints)](#paso-9-routers-endpoints)
13. [Aplicación Principal](#paso-10-aplicación-principal)
14. [Crear Base de Datos MySQL](#paso-11-crear-base-de-datos-mysql)
15. [Ejecutar la Aplicación](#paso-12-ejecutar-la-aplicación)
16. [Probar los Endpoints](#paso-13-probar-los-endpoints)
17. [Troubleshooting](#troubleshooting)

---

## Introducción

Esta guía te enseñará paso a paso cómo crear una API REST completa usando:
- **FastAPI**: Framework web moderno y rápido
- **SQLAlchemy**: ORM (Object-Relational Mapping) para interactuar con la base de datos
- **MySQL**: Sistema de gestión de base de datos
- **JWT**: Para autenticación segura con tokens
- **Bcrypt**: Para hash seguro de contraseñas

---

## Requisitos Previos

Antes de comenzar, necesitas tener instalado:
- ✅ Python 3.10 o superior
- ✅ MySQL 8.x
- ✅ Pipenv (gestor de entornos virtuales)
- ✅ Un editor de código (VS Code, PyCharm, etc.)

---

## Estructura del Proyecto

```
Bussdesk-backend/
│
├── .venv/                          # Entorno virtual (creado automáticamente por pipenv)
│                                   # Contiene todas las librerías instaladas aisladas
│
├── app/                            # 📁 Carpeta principal de la aplicación
│   │
│   ├── __init__.py                 # Hace que 'app' sea un paquete Python
│   │                               # Permite importar módulos de esta carpeta
│   │
│   ├── main.py                     # 🚀 ARCHIVO PRINCIPAL
│   │                               # Punto de entrada de la aplicación
│   │                               # Configura FastAPI, middleware y routers
│   │
│   ├── database.py                 # 🗄️ CONFIGURACIÓN DE BASE DE DATOS
│   │                               # Configura la conexión a MySQL
│   │                               # Define la sesión de base de datos
│   │                               # Crea las tablas automáticamente
│   │
│   ├── models/                     # 📊 MODELOS DE BASE DE DATOS (SQLAlchemy)
│   │   │                           # Define la ESTRUCTURA de las tablas en MySQL
│   │   │                           # Cada archivo = una tabla en la base de datos
│   │   │
│   │   ├── __init__.py             # Exporta todos los modelos
│   │   ├── user.py                 # Modelo de la tabla 'users'
│   │   └── company.py              # Modelo de la tabla 'companies'
│   │
│   ├── schemas/                    # 📋 VALIDACIÓN DE DATOS (Pydantic)
│   │   │                           # Define cómo deben verse los datos que ENTRAN y SALEN
│   │   │                           # Valida tipos de datos, formatos, etc.
│   │   │
│   │   ├── __init__.py             # Exporta todos los schemas
│   │   ├── user.py                 # Schemas para usuarios (request/response)
│   │   └── company.py              # Schemas para compañías (request/response)
│   │
│   ├── routers/                    # 🛣️ RUTAS/ENDPOINTS DE LA API
│   │   │                           # Define las URLs y qué hacer cuando se llaman
│   │   │                           # Ejemplo: POST /users/register
│   │   │
│   │   ├── __init__.py             # Archivo de inicialización
│   │   ├── auth.py                 # Rutas de autenticación (login)
│   │   ├── users.py                # Rutas de usuarios (CRUD)
│   │   └── companies.py            # Rutas de compañías (CRUD)
│   │
│   ├── services/                   # 💼 LÓGICA DE NEGOCIO
│   │   │                           # Contiene la lógica compleja de la aplicación
│   │   │                           # Separa la lógica de los endpoints (código más limpio)
│   │   │
│   │   ├── __init__.py             # Archivo de inicialización
│   │   ├── auth_service.py         # Lógica de autenticación (login, tokens)
│   │   ├── user_service.py         # Lógica de usuarios (crear, obtener, etc.)
│   │   └── company_service.py      # Lógica de compañías (crear, obtener, etc.)
│   │
│   └── utils/                      # 🔧 UTILIDADES Y HERRAMIENTAS
│       │                           # Funciones auxiliares usadas en toda la app
│       │
│       ├── __init__.py             # Archivo de inicialización
│       ├── security.py             # Funciones de seguridad (hash, JWT, etc.)
│       └── dependencies.py         # Dependencias reutilizables (autenticación)
│
├── .env                            # 🔐 VARIABLES DE ENTORNO (NO SUBIR A GIT)
│                                   # Contiene información sensible (contraseñas, keys)
│
├── .gitignore                      # 🚫 Archivos que Git debe ignorar
│                                   # Evita subir archivos sensibles o innecesarios
│
├── Pipfile                         # 📦 DEPENDENCIAS DEL PROYECTO
│                                   # Lista de librerías necesarias
│
├── Pipfile.lock                    # 🔒 VERSIONES EXACTAS DE DEPENDENCIAS
│                                   # Garantiza que todos usen las mismas versiones
│
└── README.md                       # 📖 Este archivo (documentación)
```

### 🧠 ¿Por qué esta estructura?

1. **Separación de responsabilidades**: Cada carpeta tiene un propósito específico
2. **Escalabilidad**: Fácil agregar nuevas funcionalidades sin desorden
3. **Mantenibilidad**: Código organizado = más fácil de entender y modificar
4. **Testing**: Estructura facilita crear tests para cada componente
5. **Colaboración**: Otros desarrolladores entienden rápido el proyecto

---

## Paso 1: Instalación de Dependencias

### ¿Qué son las dependencias?
Son librerías/paquetes de código que otros desarrolladores crearon y que usaremos en nuestro proyecto.

### Archivo `Pipfile`

```toml
[[source]]
url = "https://pypi.org/simple"    # De dónde se descargan los paquetes
verify_ssl = true                   # Verificar seguridad SSL
name = "pypi"                       # Nombre del repositorio

[packages]
# 🌐 FastAPI - Framework web moderno
fastapi = "*"                       # El '*' significa "última versión"

# 🚀 Uvicorn - Servidor ASGI para ejecutar FastAPI
uvicorn = {extras = ["standard"], version = "*"}
# "standard" incluye dependencias adicionales como watchfiles

# 🗄️ SQLAlchemy - ORM para trabajar con bases de datos
sqlalchemy = "*"                    # Permite trabajar con MySQL usando Python

# 🐬 PyMySQL - Driver de MySQL para Python
pymysql = "*"                       # Necesario para que SQLAlchemy se conecte a MySQL

# 🔐 Cryptography - Para cifrado y seguridad
cryptography = "*"                  # Usado por PyMySQL para conexiones seguras

# 📄 Python-dotenv - Para leer archivos .env
python-dotenv = "*"                 # Carga variables de entorno desde .env

# ✅ Pydantic - Validación de datos
pydantic = {extras = ["email"], version = "*"}
# Valida tipos de datos y formatos (como emails)

# 🔒 Bcrypt - Hash de contraseñas
bcrypt = "*"                        # Para hacer hash seguro de contraseñas

# 🎫 Python-jose - Para trabajar con JWT (tokens)
python-jose = {extras = ["cryptography"], version = "*"}
# Crea y verifica tokens JWT para autenticación

# 🔐 Passlib - Librería de hash de contraseñas
passlib = {extras = ["bcrypt"], version = "*"}
# Complemento para manejar diferentes algoritmos de hash

[dev-packages]
# Aquí irían paquetes solo para desarrollo (tests, linters, etc.)

[requires]
python_version = "3.14"             # Versión de Python requerida
```

### Comandos para instalar

```bash
# 1. Instalar todas las dependencias
pipenv install

# 2. Si quieres instalar una nueva dependencia después
pipenv install nombre-del-paquete

# 3. Para eliminar una dependencia
pipenv uninstall nombre-del-paquete
```

---

## Paso 2: Estructura de Carpetas

### Crear todas las carpetas y archivos vacíos

```bash
# En Windows (Command Prompt o PowerShell)
mkdir app
mkdir app\models
mkdir app\schemas
mkdir app\routers
mkdir app\services
mkdir app\utils

# Crear archivos __init__.py (para que Python reconozca las carpetas como paquetes)
type nul > app\__init__.py
type nul > app\models\__init__.py
type nul > app\schemas\__init__.py
type nul > app\routers\__init__.py
type nul > app\services\__init__.py
type nul > app\utils\__init__.py

# En Linux/Mac
mkdir -p app/{models,schemas,routers,services,utils}
touch app/__init__.py
touch app/models/__init__.py
touch app/schemas/__init__.py
touch app/routers/__init__.py
touch app/services/__init__.py
touch app/utils/__init__.py
```

---

## Paso 3: Configuración del Entorno

### Archivo `.env`

Este archivo contiene información sensible y configuraciones que pueden cambiar según el entorno (desarrollo, producción, etc.)

```env
# 🗄️ DATABASE - Configuración de la base de datos
# Formato: mysql+pymysql://usuario:contraseña@host:puerto/nombre_base_datos
DATABASE_URL=mysql+pymysql://root:tu_password@localhost:3306/bussdesk_db
# - mysql+pymysql: Tipo de base de datos y driver
# - root: Usuario de MySQL
# - tu_password: Contraseña del usuario (¡CÁMBIALA!)
# - localhost: Servidor (tu computadora)
# - 3306: Puerto por defecto de MySQL
# - bussdesk_db: Nombre de tu base de datos

# 🔐 SECURITY - Configuración de seguridad
SECRET_KEY=tu_clave_secreta_super_segura_cambiala_en_produccion
# Esta clave se usa para firmar los tokens JWT
# DEBE ser una cadena aleatoria y segura
# En producción usa algo como: openssl rand -hex 32

ALGORITHM=HS256
# Algoritmo de cifrado para JWT
# HS256 es el más común y seguro

ACCESS_TOKEN_EXPIRE_MINUTES=30
# Tiempo en minutos antes de que expire un token
# Después de este tiempo, el usuario debe hacer login de nuevo

# 🌐 CORS - Cross-Origin Resource Sharing
CORS_ORIGINS=http://localhost:3000,http://localhost:3001
# Lista de URLs permitidas para hacer peticiones a tu API
# Separadas por comas
# Necesario cuando tu frontend está en un dominio diferente
```

### ⚠️ IMPORTANTE: Archivo `.gitignore`

```gitignore
# 🔐 Archivos sensibles (NO SUBIR A GIT)
.env                    # Contiene contraseñas y keys

# 🐍 Python
__pycache__/            # Archivos compilados de Python (.pyc)
*.py[cod]               # Archivos compilados con diferentes optimizaciones
*$py.class              # Archivos de bytecode

# 📦 Entornos virtuales
.venv/                  # Entorno virtual de pipenv
venv/                   # Otros entornos virtuales
env/

# 📝 Logs
*.log                   # Archivos de registro

# 💻 Sistema operativo
.DS_Store               # Archivos de macOS
Thumbs.db               # Archivos de Windows
```

---

## Paso 4: Configuración de la Base de Datos

### Archivo `app/database.py`

```python
# 📚 IMPORTACIONES
from sqlalchemy import create_engine              # Para crear conexión a la BD
from sqlalchemy.ext.declarative import declarative_base  # Base para modelos
from sqlalchemy.orm import sessionmaker           # Para crear sesiones de BD
import os                                         # Para leer variables del sistema
from dotenv import load_dotenv                    # Para cargar .env

# 🔄 Cargar variables de entorno desde archivo .env
load_dotenv()
# Esto lee el archivo .env y carga las variables en el sistema
# Ahora podemos usar os.getenv() para acceder a ellas

# 🔗 Obtener URL de conexión a la base de datos
DATABASE_URL = os.getenv("DATABASE_URL")
# Obtiene la variable DATABASE_URL del archivo .env
# Ejemplo: "mysql+pymysql://root:password@localhost:3306/bussdesk_db"

# 🏗️ Crear el motor de base de datos
engine = create_engine(DATABASE_URL, echo=True)
# - create_engine(): Crea la conexión a MySQL
# - DATABASE_URL: Cadena de conexión
# - echo=True: Muestra en consola todas las consultas SQL (útil para debug)
#   En producción, usar echo=False

# 🔧 Crear fábrica de sesiones
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# - sessionmaker: Crea una clase para generar sesiones
# - autocommit=False: No confirmar cambios automáticamente (más control)
# - autoflush=False: No enviar cambios a BD automáticamente
# - bind=engine: Vincular a nuestra conexión de base de datos

# 📦 Crear clase base para modelos
Base = declarative_base()
# Todos los modelos heredarán de esta clase
# Es lo que permite que SQLAlchemy sepa que son tablas

# 🎯 Función dependency para obtener sesión de BD
def get_db():
    """
    Dependency que proporciona una sesión de base de datos.
    
    ¿Cómo funciona?
    1. Crea una nueva sesión
    2. La "presta" (yield) al endpoint que la necesite
    3. Cuando el endpoint termina, cierra la sesión automáticamente
    
    Se usa así en los endpoints:
    def mi_endpoint(db: Session = Depends(get_db)):
        # Aquí puedes usar 'db' para consultas
    """
    db = SessionLocal()              # Crear nueva sesión
    try:
        yield db                      # Prestar la sesión
    finally:
        db.close()                   # Cerrar sesión (¡SIEMPRE!)
        # El finally asegura que se cierre incluso si hay error

# 🚀 Función para inicializar la base de datos
def init_db():
    """
    Crea todas las tablas en la base de datos.
    
    ¿Cuándo se llama?
    - Al iniciar la aplicación (en main.py)
    - Solo crea las tablas que NO existen
    - No borra datos existentes
    """
    Base.metadata.create_all(bind=engine)
    # - Base.metadata: Información de todos los modelos
    # - create_all(): Crear todas las tablas definidas
    # - bind=engine: Usar nuestra conexión a MySQL
```

### 🧠 Conceptos importantes:

**Engine (Motor)**
- Es la conexión real a MySQL
- Se crea una vez y se reutiliza
- Maneja el pool de conexiones

**Session (Sesión)**
- Es una "conversación" con la base de datos
- Permite hacer consultas (SELECT, INSERT, etc.)
- Debe cerrarse después de usarse

**Base**
- Clase padre de todos los modelos
- Permite a SQLAlchemy identificar qué clases son tablas

---

## Paso 5: Modelos SQLAlchemy

Los modelos definen **cómo se verán las tablas en MySQL**.

### Archivo `app/models/__init__.py`

```python
# 📦 EXPORTAR TODOS LOS MODELOS
# Esto permite importar así: from app.models import User, Company
# En lugar de: from app.models.user import User

from app.models.user import User          # Importar modelo User
from app.models.company import Company    # Importar modelo Company

# __all__ define qué se exporta cuando alguien hace: from app.models import *
__all__ = ["User", "Company"]
```

### Archivo `app/models/user.py`

```python
# 📚 IMPORTACIONES
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
# Column: Define una columna en la tabla
# Integer, String, Boolean, DateTime: Tipos de datos
# ForeignKey: Para relaciones entre tablas

from sqlalchemy.orm import relationship   # Para definir relaciones
from sqlalchemy.sql import func          # Funciones SQL (NOW(), etc.)
from app.database import Base            # Clase base de todos los modelos

# 👤 MODELO DE USUARIO
class User(Base):
    """
    Modelo que representa la tabla 'users' en MySQL.
    
    Cada instancia de esta clase = una fila en la tabla.
    Cada atributo = una columna en la tabla.
    """
    
    # 📋 Nombre de la tabla en MySQL
    __tablename__ = "users"
    # La tabla se llamará 'users' (no 'User')
    
    # 🔑 COLUMNAS (cada línea = una columna en MySQL)
    
    id = Column(Integer, primary_key=True, index=True)
    # - Integer: Tipo de dato (números enteros)
    # - primary_key=True: Es la clave primaria (única, auto-incrementable)
    # - index=True: Crea un índice (búsquedas más rápidas)
    
    username = Column(String(50), unique=True, index=True, nullable=False)
    # - String(50): Texto de máximo 50 caracteres
    # - unique=True: No puede haber dos usernames iguales
    # - index=True: Índice para búsquedas rápidas por username
    # - nullable=False: NO puede ser NULL (obligatorio)
    
    email = Column(String(100), unique=True, index=True, nullable=False)
    # Similar a username pero con 100 caracteres
    # El email también debe ser único
    
    phone = Column(String(20), nullable=True)
    # - nullable=True: PUEDE ser NULL (opcional)
    # No tiene unique=True, puede haber teléfonos repetidos
    
    hashed_password = Column(String(255), nullable=False)
    # Guarda la contraseña HASHEADA (no el texto plano)
    # 255 caracteres es suficiente para bcrypt hash
    
    is_active = Column(Boolean, default=True)
    # - Boolean: True o False
    # - default=True: Si no se especifica, será True
    # Útil para "desactivar" usuarios sin borrarlos
    
    is_company_admin = Column(Boolean, default=False)
    # Indica si el usuario es admin de una compañía
    # Por defecto es False (usuario normal)
    
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=True)
    # - ForeignKey("companies.id"): Relación con tabla companies
    # - nullable=True: Un usuario puede NO pertenecer a ninguna compañía
    # Esto crea la relación muchos-a-uno (muchos users -> una company)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    # - DateTime(timezone=True): Fecha y hora con zona horaria
    # - server_default=func.now(): MySQL pone la fecha actual automáticamente
    # Se llena automáticamente al crear el registro
    
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    # - onupdate=func.now(): Se actualiza automáticamente al modificar
    # Útil para saber cuándo fue la última modificación
    
    # 🔗 RELACIONES
    company = relationship("Company", back_populates="users")
    # - relationship(): Define relación con otra tabla
    # - "Company": Nombre de la clase (modelo) relacionada
    # - back_populates="users": Nombre del atributo en Company que apunta aquí
    # Permite hacer: user.company para obtener la compañía del usuario
    
    # 🖨️ REPRESENTACIÓN
    def __repr__(self):
        """
        Define cómo se ve el objeto al imprimirlo.
        Útil para debugging.
        """
        return f"<User {self.username}>"
        # Ejemplo: <User john_doe>
```

### Archivo `app/models/company.py`

```python
# 📚 IMPORTACIONES
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

# 🏢 MODELO DE COMPAÑÍA
class Company(Base):
    """
    Modelo que representa la tabla 'companies' en MySQL.
    
    Una compañía puede tener muchos usuarios (relación uno-a-muchos).
    """
    
    __tablename__ = "companies"
    
    # 🔑 COLUMNAS
    id = Column(Integer, primary_key=True, index=True)
    
    name = Column(String(100), unique=True, index=True, nullable=False)
    # El nombre de la compañía debe ser único
    
    email = Column(String(100), unique=True, index=True, nullable=False)
    # Email de contacto de la compañía (único)
    
    phone = Column(String(20), nullable=True)
    # Teléfono de la compañía (opcional)
    
    country = Column(String(50), nullable=False)
    # País donde opera la compañía
    # 50 caracteres es suficiente para nombres de países
    
    admin_name = Column(String(100), nullable=False)
    # Nombre del administrador principal de la compañía
    
    hashed_password = Column(String(255), nullable=False)
    # Contraseña hasheada para login de la compañía
    
    is_active = Column(Boolean, default=True)
    # Si la compañía está activa
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # 🔗 RELACIONES
    users = relationship("User", back_populates="company")
    # - users: Lista de usuarios que pertenecen a esta compañía
    # - back_populates="company": Apunta al atributo 'company' en User
    # Permite hacer: company.users para obtener todos sus usuarios
    
    def __repr__(self):
        return f"<Company {self.name}>"
```

### 🧠 Relaciones entre tablas

```
┌─────────────┐         ┌──────────────┐
│  companies  │ 1     N │    users     │
│─────────────│◄────────│──────────────│
│ id          │         │ id           │
│ name        │         │ username     │
│ email       │         │ email        │
│             │         │ company_id   │◄─── FK
└─────────────┘         └──────────────┘

1 compañía puede tener N usuarios
1 usuario pertenece a 1 compañía (o ninguna)
```

---

## Paso 6: Schemas Pydantic

Los schemas definen **cómo deben verse los datos que entran y salen** de la API.

### ¿Por qué schemas separados de modelos?

- **Modelos**: Cómo se guardan los datos en MySQL
- **Schemas**: Cómo se envían/reciben los datos en JSON

### Archivo `app/schemas/__init__.py`

```python
# 📦 EXPORTAR TODOS LOS SCHEMAS
from app.schemas.user import UserCreate, UserLogin, UserResponse, Token
from app.schemas.company import CompanyCreate, CompanyLogin, CompanyResponse

__all__ = [
    "UserCreate",
    "UserLogin",
    "UserResponse",
    "Token",
    "CompanyCreate",
    "CompanyLogin",
    "CompanyResponse",
]
```

### Archivo `app/schemas/user.py`

```python
# 📚 IMPORTACIONES
from pydantic import BaseModel, EmailStr, Field
# BaseModel: Clase base de Pydantic
# EmailStr: Valida que sea un email válido
# Field: Para agregar validaciones adicionales

from typing import Optional       # Para campos opcionales
from datetime import datetime     # Para fechas

# 👤 SCHEMAS DE USUARIO

# 📋 Schema base (campos comunes)
class UserBase(BaseModel):
    """
    Schema base con campos comunes de usuario.
    Otros schemas heredan de este.
    """
    email: EmailStr
    # EmailStr valida automáticamente que sea un email válido
    # Ejemplo válido: "user@example.com"
    # Ejemplo inválido: "not-an-email"
    
    username: str = Field(..., min_length=3, max_length=50)
    # - ...: Campo obligatorio (no tiene valor por defecto)
    # - min_length=3: Mínimo 3 caracteres
    # - max_length=50: Máximo 50 caracteres
    # Si no cumple, Pydantic lanza error automáticamente
    
    phone: Optional[str] = None
    # - Optional[str]: Puede ser string o None
    # - = None: Valor por defecto es None (campo opcional)

# ✏️ Schema para CREAR usuario (REQUEST)
class UserCreate(UserBase):
    """
    Schema para recibir datos al crear un usuario.
    Hereda de UserBase y agrega el campo password.
    """
    password: str = Field(..., min_length=8)
    # Contraseña obligatoria con mínimo 8 caracteres
    # NO se guarda así en la BD (se hashea primero)

# 🔐 Schema para LOGIN (REQUEST)
class UserLogin(BaseModel):
    """
    Schema para recibir datos de login.
    Solo necesita email y password.
    """
    email: EmailStr
    password: str
    # No validamos longitud aquí porque es un login,
    # no una creación de cuenta

# 📤 Schema para RESPUESTA (RESPONSE)
class UserResponse(UserBase):
    """
    Schema para enviar datos de usuario al cliente.
    NO incluye la contraseña (seguridad).
    """
    id: int                          # ID del usuario
    is_active: bool                  # Si está activo
    is_company_admin: bool           # Si es admin
    company_id: Optional[int]        # ID de compañía (puede ser None)
    created_at: datetime             # Cuándo se creó
    
    class Config:
        """
        Configuración de Pydantic.
        """
        from_attributes = True
        # Permite crear el schema desde un modelo SQLAlchemy
        # Antes se llamaba orm_mode = True

# 🎫 Schema para TOKEN (RESPONSE)
class Token(BaseModel):
    """
    Schema para la respuesta de login exitoso.
    Devuelve el token JWT.
    """
    access_token: str               # El token JWT
    token_type: str                 # Tipo de token (siempre "bearer")

# 📋 Schema para datos del TOKEN (interno)
class TokenData(BaseModel):
    """
    Schema para datos guardados dentro del token.
    No se envía al cliente, es interno.
    """
    email: Optional[str] = None
    # Email del usuario que hizo login
```

### Archivo `app/schemas/company.py`

```python
# Similar estructura a user.py

from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

# 🏢 SCHEMAS DE COMPAÑÍA

class CompanyBase(BaseModel):
    """Schema base de compañía"""
    name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    phone: Optional[str] = None
    country: str = Field(..., min_length=2, max_length=50)
    # País mínimo 2 caracteres (código ISO)
    admin_name: str = Field(..., min_length=3, max_length=100)

class CompanyCreate(CompanyBase):
    """Schema para crear compañía"""
    password: str = Field(..., min_length=8)

class CompanyLogin(BaseModel):
    """Schema para login de compañía"""
    email: EmailStr
    password: str

class CompanyResponse(CompanyBase):
    """Schema para respuesta de compañía"""
    id: int
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True
```

### 🧠 Flujo de datos con schemas

```
📱 Cliente envía JSON:
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "securepass123"
}
      ⬇️
✅ Pydantic valida con UserCreate
      ⬇️
💼 Service hashea la password
      ⬇️
🗄️ SQLAlchemy guarda en MySQL (modelo User)
      ⬇️
📤 SQLAlchemy devuelve el objeto guardado
      ⬇️
✅ Pydantic convierte a UserResponse (sin password)
      ⬇️
📱 Cliente recibe JSON:
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "is_active": true,
  ...
}
```

---

## Paso 7: Utilidades de Seguridad

### Archivo `app/utils/security.py`

```python
# 📚 IMPORTACIONES
from datetime import datetime, timedelta      # Para fechas y tiempo
from typing import Optional                   # Para parámetros opcionales
from jose import JWTError, jwt               # Para crear/verificar tokens JWT
from passlib.context import CryptContext     # Para hash de contraseñas
import os                                     # Para variables de entorno
from dotenv import load_dotenv               # Para cargar .env

# 🔄 Cargar variables de entorno
load_dotenv()

# 🔑 Obtener configuración de seguridad desde .env
SECRET_KEY = os.getenv("SECRET_KEY")
# Clave secreta para firmar tokens (debe ser muy segura)

ALGORITHM = os.getenv("ALGORITHM")
# Algoritmo de cifrado (HS256 es estándar)

ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))
# Minutos antes de que expire un token (default 30)
# int() convierte el string a número

# 🔐 Configurar contexto de contraseñas
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
# - schemes=["bcrypt"]: Usar algoritmo bcrypt para hash
# - deprecated="auto": Actualizar hashes antiguos automáticamente
# bcrypt es uno de los más seguros para contraseñas

# 🔍 FUNCIÓN: Verificar contraseña
def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifica si una contraseña en texto plano coincide con su hash.
    
    Args:
        plain_password: Contraseña que el usuario escribió
        hashed_password: Hash guardado en la base de datos
    
    Returns:
        True si coinciden, False si no
    
    Ejemplo:
        >>> verify_password("mipass123", "$2b$12$...")
        True
    """
    return pwd_context.verify(plain_password, hashed_password)
    # pwd_context.verify() hace todo el trabajo:
    # 1. Hashea plain_password con el mismo salt
    # 2. Compara con hashed_password
    # 3. Devuelve True/False

# 🔒 FUNCIÓN: Crear hash de contraseña
def get_password_hash(password: str) -> str:
    """
    Crea un hash seguro de una contraseña.
    
    Args:
        password: Contraseña en texto plano
    
    Returns:
        Hash de la contraseña
    
    Ejemplo:
        >>> get_password_hash("mipass123")
        "$2b$12$abcd1234..."
    """
    return pwd_context.hash(password)
    # Crea un hash único incluso si dos usuarios tienen la misma password
    # Gracias al "salt" (valor aleatorio agregado)

# 🎫 FUNCIÓN: Crear token JWT
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    Crea un token JWT para autenticación.
    
    Args:
        data: Datos a guardar en el token (generalmente {"sub": email})
        expires_delta: Tiempo de expiración (opcional)
    
    Returns:
        Token JWT como string
    
    ¿Qué es un JWT?
    Es un token que contiene información codificada y firmada.
    Se envía al usuario después del login y él lo incluye en cada petición.
    
    Estructura del JWT:
    header.payload.signature
    
    Ejemplo:
        >>> create_access_token({"sub": "user@example.com"})
        "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
    """
    # Copiar datos para no modificar el original
    to_encode = data.copy()
    
    # Calcular tiempo de expiración
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
        # Por defecto expira en 15 minutos
    
    # Agregar expiración a los datos
    to_encode.update({"exp": expire})
    # "exp" es un claim estándar de JWT para expiración
    
    # Crear y firmar el token
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    # - to_encode: Datos a incluir
    # - SECRET_KEY: Clave para firmar (solo el servidor la conoce)
    # - ALGORITHM: Cómo se firma (HS256)
    
    return encoded_jwt

# 🔓 FUNCIÓN: Decodificar token JWT
def decode_token(token: str):
    """
    Decodifica y verifica un token JWT.
    
    Args:
        token: Token JWT recibido del cliente
    
    Returns:
        Datos del token si es válido, None si es inválido
    
    Verifica:
    1. Que la firma sea correcta (no ha sido modificado)
    2. Que no haya expirado
    3. Que tenga el formato correcto
    """
    try:
        # Intentar decodificar
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        # Si el token es inválido o expiró, lanza JWTError
        return payload
    except JWTError:
        # Token inválido, expirado o manipulado
        return None
```

### Archivo `app/utils/dependencies.py`

```python
# 📚 IMPORTACIONES
from fastapi import Depends, HTTPException, status
# Depends: Para inyección de dependencias
# HTTPException: Para lanzar errores HTTP
# status: Códigos de estado HTTP

from fastapi.security import OAuth2PasswordBearer
# OAuth2PasswordBearer: Para autenticación con tokens

from sqlalchemy.orm import Session            # Tipo de sesión de BD
from jose import JWTError, jwt               # Para trabajar con JWT
from app.database import get_db              # Dependency de sesión BD
from app.models.user import User             # Modelo de usuario
from app.models.company import Company       # Modelo de compañía
from app.utils.security import SECRET_KEY, ALGORITHM  # Config de seguridad
import os

# 🔐 Configurar OAuth2
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")
# - tokenUrl: URL donde el cliente obtiene el token (login)
# - Esto crea un endpoint de docs con botón "Authorize"
# - Automáticamente extrae el token del header Authorization

# 👤 FUNCIÓN: Obtener usuario actual
def get_current_user(
    token: str = Depends(oauth2_scheme),
    # oauth2_scheme obtiene el token del header automáticamente
    # Header: Authorization: Bearer <token>
    
    db: Session = Depends(get_db)
    # Obtiene sesión de BD usando la dependency get_db
):
    """
    Obtiene el usuario actual desde el token JWT.
    
    Esta es una DEPENDENCY que se usa en endpoints protegidos.
    
    Flujo:
    1. Cliente envía token en header Authorization
    2. oauth2_scheme extrae el token
    3. Decodificamos el token
    4. Buscamos el usuario en BD
    5. Devolvemos el usuario
    
    Si algo falla, lanza error 401 (no autorizado)
    
    Uso en endpoint:
        @app.get("/profile")
        def get_profile(current_user: User = Depends(get_current_user)):
            return current_user
    """
    
    # Preparar excepción por si algo falla
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        # 401 = No autorizado
        detail="Could not validate credentials",
        # Mensaje de error
        headers={"WWW-Authenticate": "Bearer"},
        # Header estándar para autenticación Bearer
    )
    
    try:
        # 🔓 Decodificar token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        # Si el token es inválido, lanza JWTError
        
        # 📧 Extraer email del token
        email: str = payload.get("sub")
        # "sub" (subject) es donde guardamos el email
        
        if email is None:
            # Token válido pero sin email (raro, pero posible)
            raise credentials_exception
            
    except JWTError:
        # Token inválido, expirado o manipulado
        raise credentials_exception
    
    # 🔍 Buscar usuario en BD
    user = db.query(User).filter(User.email == email).first()
    # .query(User): Consultar tabla users
    # .filter(...): WHERE email = email
    # .first(): Obtener primer resultado (o None)
    
    if user is None:
        # Usuario no existe en BD
        raise credentials_exception
    
    # ✅ Todo bien, devolver usuario
    return user

# 🏢 FUNCIÓN: Obtener compañía actual
def get_current_company(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    """
    Similar a get_current_user pero para compañías.
    
    Obtiene la compañía actual desde el token JWT.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    # Buscar compañía en lugar de usuario
    company = db.query(Company).filter(Company.email == email).first()
    if company is None:
        raise credentials_exception
    
    return company
```

---

## Paso 8: Servicios (Lógica de Negocio)

Los servicios contienen la **lógica compleja** de la aplicación. Separan la lógica de los endpoints.

### ¿Por qué usar servicios?

```
❌ SIN servicios:
router.py (100+ líneas)
- Validaciones
- Lógica de negocio
- Consultas a BD
- Todo mezclado

✅ CON servicios:
router.py (10 líneas)
- Solo recibe petición
- Llama al servicio
- Devuelve respuesta

service.py (100+ líneas)
- Toda la lógica aquí
- Fácil de testear
- Reutilizable
```

### Archivo `app/services/auth_service.py`

```python
# 📚 IMPORTACIONES
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User
from app.models.company import Company
from app.schemas.user import UserCreate, UserLogin
from app.schemas.company import CompanyCreate, CompanyLogin
from app.utils.security import (
    verify_password,
    get_password_hash,
    create_access_token
)
from datetime import timedelta
import os

# ⏱️ Tiempo de expiración de tokens
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))

# 🔍 FUNCIÓN: Autenticar usuario
def authenticate_user(db: Session, email: str, password: str):
    """
    Verifica si las credenciales de un usuario son correctas.
    
    Args:
        db: Sesión de base de datos
        email: Email del usuario
        password: Contraseña en texto plano
    
    Returns:
        Usuario si las credenciales son correctas, None si no
    
    Flujo:
    1. Buscar usuario por email
    2. Verificar que la contraseña coincida
    3. Devolver usuario o None
    """
    # Buscar usuario por email
    user = db.query(User).filter(User.email == email).first()
    
    if not user:
        # Usuario no existe
        return None
    
    # Verificar contraseña
    if not verify_password(password, user.hashed_password):
        # Contraseña incorrecta
        return None
    
    # ✅ Credenciales correctas
    return user

# 🔍 FUNCIÓN: Autenticar compañía
def authenticate_company(db: Session, email: str, password: str):
    """
    Similar a authenticate_user pero para compañías.
    """
    company = db.query(Company).filter(Company.email == email).first()
    if not company:
        return None
    if not verify_password(password, company.hashed_password):
        return None
    return company

# 🔐 FUNCIÓN: Login de usuario
def login_user(db: Session, user_login: UserLogin):
    """
    Procesa el login de un usuario.
    
    Args:
        db: Sesión de base de datos
        user_login: Datos de login (email, password)
    
    Returns:
        Dict con access_token y token_type
    
    Raises:
        HTTPException 401 si las credenciales son incorrectas
    
    Flujo:
    1. Autenticar usuario
    2. Si falla, lanzar error 401
    3. Si OK, crear token JWT
    4. Devolver token
    """
    # Autenticar
    user = authenticate_user(db, user_login.email, user_login.password)
    
    if not user:
        # Credenciales incorrectas
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            # NO decimos si el email o password están mal (seguridad)
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # ✅ Credenciales correctas
    # Crear token que expira en X minutos
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    # Crear token con el email del usuario
    access_token = create_access_token(
        data={"sub": user.email},  # "sub" = subject (email del usuario)
        expires_delta=access_token_expires
    )
    
    # Devolver token
    return {
        "access_token": access_token,
        "token_type": "bearer"
        # "bearer" es el tipo estándar para JWT
    }

# 🔐 FUNCIÓN: Login de compañía
def login_company(db: Session, company_login: CompanyLogin):
    """
    Similar a login_user pero para compañías.
    """
    company = authenticate_company(
        db,
        company_login.email,
        company_login.password
    )
    
    if not company:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": company.email},
        expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
```

### Archivo `app/services/user_service.py`

```python
# 📚 IMPORTACIONES
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User
from app.schemas.user import UserCreate
from app.utils.security import get_password_hash

# ✏️ FUNCIÓN: Crear usuario
def create_user(db: Session, user: UserCreate):
    """
    Crea un nuevo usuario en la base de datos.
    
    Args:
        db: Sesión de base de datos
        user: Datos del usuario a crear (UserCreate schema)
    
    Returns:
        Usuario creado (modelo User)
    
    Raises:
        HTTPException 400 si el email o username ya existen
    
    Flujo:
    1. Verificar que email no exista
    2. Verificar que username no exista
    3. Hashear contraseña
    4. Crear usuario en BD
    5. Devolver usuario creado
    """
    
    # 📧 Verificar si el email ya existe
    db_user = db.query(User).filter(User.email == user.email).first()
    # .first() devuelve el usuario o None
    
    if db_user:
        # Email ya registrado
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            # 400 = Bad Request (petición incorrecta)
            detail="Email already registered"
        )
    
    # 👤 Verificar si el username ya existe
    db_user = db.query(User).filter(User.username == user.username).first()
    
    if db_user:
        # Username ya tomado
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken"
        )
    
    # ✅ Todo bien, crear usuario
    
    # 🔒 Hashear contraseña
    hashed_password = get_password_hash(user.password)
    # NUNCA guardar contraseñas en texto plano
    
    # 📝 Crear instancia del modelo
    db_user = User(
        username=user.username,
        email=user.email,
        phone=user.phone,
        hashed_password=hashed_password
        # Los campos con default (is_active, etc.) se llenan solos
    )
    
    # 💾 Guardar en base de datos
    db.add(db_user)              # Agregar a la sesión
    db.commit()                  # Confirmar cambios (INSERT)
    db.refresh(db_user)          # Actualizar objeto con datos de BD (id, created_at, etc.)
    
    return db_user

# 🔍 FUNCIÓN: Obtener usuario por ID
def get_user_by_id(db: Session, user_id: int):
    """
    Obtiene un usuario específico por su ID.
    
    Args:
        db: Sesión de base de datos
        user_id: ID del usuario
    
    Returns:
        Usuario encontrado
    
    Raises:
        HTTPException 404 si el usuario no existe
    """
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            # 404 = Not Found (no encontrado)
            detail="User not found"
        )
    
    return user

# 📋 FUNCIÓN: Obtener todos los usuarios
def get_all_users(db: Session, skip: int = 0, limit: int = 100):
    """
    Obtiene una lista de usuarios con paginación.
    
    Args:
        db: Sesión de base de datos
        skip: Cuántos registros saltar (para paginación)
        limit: Máximo de registros a devolver
    
    Returns:
        Lista de usuarios
    
    Ejemplo:
        Página 1: skip=0, limit=10 → usuarios 1-10
        Página 2: skip=10, limit=10 → usuarios 11-20
    """
    return db.query(User).offset(skip).limit(limit).all()
    # .offset(skip): Saltar X registros
    # .limit(limit): Devolver máximo X registros
    # .all(): Obtener todos los resultados
```

### Archivo `app/services/company_service.py`

```python
# Similar a user_service.py pero para compañías

from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.company import Company
from app.schemas.company import CompanyCreate
from app.utils.security import get_password_hash

def create_company(db: Session, company: CompanyCreate):
    """
    Crea una nueva compañía.
    Similar a create_user pero verifica nombre de compañía.
    """
    # Verificar email
    db_company = db.query(Company).filter(Company.email == company.email).first()
    if db_company:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Verificar nombre de compañía
    db_company = db.query(Company).filter(Company.name == company.name).first()
    if db_company:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Company name already taken"
        )
    
    # Crear compañía
    hashed_password = get_password_hash(company.password)
    db_company = Company(
        name=company.name,
        email=company.email,
        phone=company.phone,
        country=company.country,
        admin_name=company.admin_name,
        hashed_password=hashed_password
    )
    
    db.add(db_company)
    db.commit()
    db.refresh(db_company)
    
    return db_company

def get_company_by_id(db: Session, company_id: int):
    """Obtiene compañía por ID"""
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Company not found"
        )
    return company

def get_all_companies(db: Session, skip: int = 0, limit: int = 100):
    """Obtiene todas las compañías con paginación"""
    return db.query(Company).offset(skip).limit(limit).all()
```

---

## Paso 9: Routers (Endpoints)

Los routers definen las **URLs de la API** y **qué hacer cuando se llaman**.

### Archivo `app/routers/auth.py`

```python
# 📚 IMPORTACIONES
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.user import UserLogin, Token
from app.schemas.company import CompanyLogin
from app.services.auth_service import login_user, login_company

# 🛣️ Crear router
router = APIRouter(
    prefix="/auth",
    # Todas las rutas empiezan con /auth
    # Ejemplo: /auth/login/user
    
    tags=["Authentication"]
    # Tag para agrupar en la documentación
)

# 🔐 ENDPOINT: Login de usuario
@router.post("/login/user", response_model=Token)
# - @router.post: Método HTTP POST
# - "/login/user": URL relativa (completa: /auth/login/user)
# - response_model=Token: FastAPI valida que la respuesta tenga este formato

def login_user_endpoint(
    user_login: UserLogin,
    # FastAPI automáticamente:
    # 1. Lee el JSON del body
    # 2. Valida con UserLogin schema
    # 3. Si es inválido, devuelve error 422
    
    db: Session = Depends(get_db)
    # Depends(get_db) inyecta una sesión de BD
):
    """
    Endpoint para login de usuarios.
    
    Request body:
    {
        "email": "user@example.com",
        "password": "mypassword"
    }
    
    Response:
    {
        "access_token": "eyJhbGc...",
        "token_type": "bearer"
    }
    """
    # Llamar al servicio
    return login_user(db, user_login)
    # El servicio hace todo el trabajo
    # Este endpoint solo recibe y devuelve

# 🔐 ENDPOINT: Login de compañía
@router.post("/login/company", response_model=Token)
def login_company_endpoint(
    company_login: CompanyLogin,
    db: Session = Depends(get_db)
):
    """
    Endpoint para login de compañías.
    Similar a login de usuarios.
    """
    return login_company(db, company_login)
```

### Archivo `app/routers/users.py`

```python
# 📚 IMPORTACIONES
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List  # Para listas tipadas
from app.database import get_db
from app.schemas.user import UserCreate, UserResponse
from app.services.user_service import (
    create_user,
    get_user_by_id,
    get_all_users
)
from app.utils.dependencies import get_current_user
from app.models.user import User

# 🛣️ Crear router
router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

# ✏️ ENDPOINT: Registrar usuario
@router.post("/register", response_model=UserResponse, status_code=201)
# - status_code=201: Created (recurso creado exitosamente)
# - response_model=UserResponse: Respuesta sin contraseña

def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    """
    Endpoint para registrar un nuevo usuario.
    
    Request body:
    {
        "username": "john_doe",
        "email": "john@example.com",
        "password": "securepass123",
        "phone": "+1234567890"  // opcional
    }
    
    Response: (201 Created)
    {
        "id": 1,
        "username": "john_doe",
        "email": "john@example.com",
        "phone": "+1234567890",
        "is_active": true,
        "is_company_admin": false,
        "company_id": null,
        "created_at": "2024-01-01T12:00:00"
    }
    """
    return create_user(db, user)

# 👤 ENDPOINT: Obtener usuario actual
@router.get("/me", response_model=UserResponse)
def read_users_me(
    current_user: User = Depends(get_current_user)
    # get_current_user es una dependency que:
    # 1. Verifica el token
    # 2. Busca el usuario en BD
    # 3. Lo devuelve
):
    """
    Endpoint para obtener datos del usuario actual (quien hizo login).
    
    Headers requeridos:
    Authorization: Bearer <token>
    
    Response:
    {
        "id": 1,
        "username": "john_doe",
        ...
    }
    """
    # Ya tenemos el usuario gracias a get_current_user
    return current_user

# 🔍 ENDPOINT: Obtener usuario por ID
@router.get("/{user_id}", response_model=UserResponse)
# {user_id}: Path parameter (parte de la URL)
# Ejemplo: GET /users/5 → user_id = 5

def read_user(
    user_id: int,
    # FastAPI extrae user_id de la URL automáticamente
    # Si no es un número, devuelve error 422
    
    db: Session = Depends(get_db)
):
    """
    Obtiene un usuario específico por su ID.
    
    Ejemplo:
    GET /users/5
    
    Response:
    {
        "id": 5,
        "username": "some_user",
        ...
    }
    """
    return get_user_by_id(db, user_id)

# 📋 ENDPOINT: Listar usuarios
@router.get("/", response_model=List[UserResponse])
# List[UserResponse]: La respuesta es una lista de usuarios

def read_users(
    skip: int = 0,
    limit: int = 100,
    # Query parameters (van después del ?)
    # Ejemplo: GET /users?skip=10&limit=20
    # Si no se especifican, usan los valores por defecto
    
    db: Session = Depends(get_db)
):
    """
    Obtiene una lista de usuarios con paginación.
    
    Query parameters:
    - skip: Cuántos registros saltar (default: 0)
    - limit: Máximo de registros (default: 100)
    
    Ejemplo:
    GET /users?skip=0&limit=10
    
    Response:
    [
        {"id": 1, "username": "user1", ...},
        {"id": 2, "username": "user2", ...},
        ...
    ]
    """
    return get_all_users(db, skip, limit)
```

### Archivo `app/routers/companies.py`

```python
# Similar a users.py pero para compañías

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.company import CompanyCreate, CompanyResponse
from app.services.company_service import (
    create_company,
    get_company_by_id,
    get_all_companies
)
from app.utils.dependencies import get_current_company
from app.models.company import Company

router = APIRouter(
    prefix="/companies",
    tags=["Companies"]
)

@router.post("/register", response_model=CompanyResponse, status_code=201)
def register_company(
    company: CompanyCreate,
    db: Session = Depends(get_db)
):
    """Registrar nueva compañía"""
    return create_company(db, company)

@router.get("/me", response_model=CompanyResponse)
def read_company_me(
    current_company: Company = Depends(get_current_company)
):
    """Obtener compañía actual"""
    return current_company

@router.get("/{company_id}", response_model=CompanyResponse)
def read_company(
    company_id: int,
    db: Session = Depends(get_db)
):
    """Obtener compañía por ID"""
    return get_company_by_id(db, company_id)

@router.get("/", response_model=List[CompanyResponse])
def read_companies(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Listar todas las compañías"""
    return get_all_companies(db, skip, limit)
```

---

## Paso 10: Aplicación Principal

### Archivo `app/main.py`

```python
# 📚 IMPORTACIONES
from fastapi import FastAPI
# FastAPI: Clase principal para crear la aplicación

from fastapi.middleware.cors import CORSMiddleware
# Middleware para permitir peticiones desde otros dominios (frontend)

from app.routers import auth, users, companies
# Importar todos los routers

from app.database import init_db
# Función para crear tablas en BD

import os
from dotenv import load_dotenv

# 🔄 Cargar variables de entorno
load_dotenv()

# 🚀 CREAR APLICACIÓN FASTAPI
app = FastAPI(
    title="BussDesk API",
    # Título que aparece en la documentación
    
    description="API para gestión de usuarios y compañías",
    # Descripción en la documentación
    
    version="1.0.0"
    # Versión de tu API
)

# 🌐 CONFIGURAR CORS
# CORS = Cross-Origin Resource Sharing
# Permite que tu frontend (en otro dominio) haga peticiones a la API

origins = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
# Obtener lista de orígenes permitidos desde .env
# split(",") convierte "url1,url2,url3" en ["url1", "url2", "url3"]

app.add_middleware(
    CORSMiddleware,
    # Middleware de CORS
    
    allow_origins=origins,
    # Dominios permitidos para hacer peticiones
    
    allow_credentials=True,
    # Permitir envío de cookies/auth
    
    allow_methods=["*"],
    # Permitir todos los métodos HTTP (GET, POST, PUT, DELETE, etc.)
    
    allow_headers=["*"],
    # Permitir todos los headers
)

# 🛣️ INCLUIR ROUTERS
# Cada router agrupa endpoints relacionados

app.include_router(auth.router)
# Endpoints de autenticación: /auth/login/user, /auth/login/company

app.include_router(users.router)
# Endpoints de usuarios: /users/register, /users/me, etc.

app.include_router(companies.router)
# Endpoints de compañías: /companies/register, /companies/me, etc.

# 🔄 EVENTO AL INICIAR
@app.on_event("startup")
def on_startup():
    """
    Esta función se ejecuta cuando la aplicación inicia.
    Crea todas las tablas en MySQL si no existen.
    """
    init_db()
    print("✅ Base de datos inicializada")
    print("📚 Tablas creadas (si no existían)")

# 🏠 ENDPOINT RAÍZ
@app.get("/")
def root():
    """
    Endpoint de bienvenida.
    GET http://localhost:8000/
    """
    return {"message": "BussDesk API - Visit /docs for documentation"}

# 🏥 ENDPOINT DE SALUD
@app.get("/health")
def health_check():
    """
    Endpoint para verificar que la API esté funcionando.
    Útil para monitoreo en producción.
    GET http://localhost:8000/health
    """
    return {"status": "healthy"}

# ℹ️ INFORMACIÓN ADICIONAL
"""
FastAPI genera automáticamente:
- Documentación interactiva: http://localhost:8000/docs (Swagger UI)
- Documentación alternativa: http://localhost:8000/redoc (ReDoc)
- Schema OpenAPI: http://localhost:8000/openapi.json

La documentación en /docs te permite:
- Ver todos los endpoints
- Probar endpoints directamente desde el navegador
- Ver schemas de request/response
- Autenticarte con el botón "Authorize"
"""
```

### 🎯 Flujo completo de una petición

```
1️⃣ Cliente hace petición:
   POST http://localhost:8000/users/register
   Body: {"username": "john", "email": "john@example.com", ...}
   
      ⬇️

2️⃣ FastAPI recibe la petición
   - Middleware CORS verifica el origen
   - Router users.py encuentra el endpoint
   
      ⬇️

3️⃣ Pydantic valida los datos
   - UserCreate schema valida el JSON
   - Si hay errores, devuelve 422
   
      ⬇️

4️⃣ Dependency injection
   - get_db() crea sesión de BD
   - Se pasa al endpoint
   
      ⬇️

5️⃣ Endpoint llama al servicio
   - user_service.create_user()
   
      ⬇️

6️⃣ Servicio ejecuta lógica
   - Verifica email único
   - Verifica username único
   - Hashea contraseña
   - Crea usuario en BD
   
      ⬇️

7️⃣ SQLAlchemy interactúa con MySQL
   - INSERT INTO users ...
   - Devuelve usuario creado
   
      ⬇️

8️⃣ Pydantic convierte respuesta
   - UserResponse excluye password
   - Convierte a JSON
   
      ⬇️

9️⃣ FastAPI devuelve respuesta
   Status: 201 Created
   Body: {"id": 1, "username": "john", ...}
```

---

## Paso 11: Crear Base de Datos MySQL

Ahora necesitas crear la base de datos en MySQL.

### Opción A: MySQL Workbench (Recomendado - Visual)

1. **Abre MySQL Workbench**
   - Busca "MySQL Workbench" en tu menú de inicio
   
2. **Conéctate a MySQL**
   - Haz clic en "Local instance MySQL84" (o similar)
   - Introduce tu contraseña root
   
3. **Crea la base de datos**
   - En el panel de consultas, escribe:
   
   ```sql
   -- Crear base de datos
   CREATE DATABASE bussdesk_db 
   CHARACTER SET utf8mb4 
   COLLATE utf8mb4_unicode_ci;
   ```
   
   - Haz clic en el ⚡ (rayo) para ejecutar
   
4. **Verificar que se creó**
   ```sql
   -- Mostrar todas las bases de datos
   SHOW DATABASES;
   ```
   
   Deberías ver `bussdesk_db` en la lista.

### Opción B: MySQL Command Line

1. **Abre MySQL Command Line Client**
   - Busca "MySQL 8.4 Command Line Client" en el menú inicio
   
2. **Introduce tu contraseña root**

3. **Crea la base de datos**
   ```sql
   CREATE DATABASE bussdesk_db 
   CHARACTER SET utf8mb4 
   COLLATE utf8mb4_unicode_ci;
   ```
   
4. **Verificar**
   ```sql
   SHOW DATABASES;
   USE bussdesk_db;
   SHOW TABLES;
   ```
   
   Las tablas se crearán automáticamente cuando ejecutes FastAPI.

### 🧠 ¿Por qué utf8mb4?

- **utf8mb4**: Soporta todos los caracteres Unicode (incluidos emojis 😊)
- **utf8mb4_unicode_ci**: Case-insensitive, mejores comparaciones de texto
- Es el estándar moderno para MySQL

---

## Paso 12: Ejecutar la Aplicación

### 1. Activar entorno virtual

```bash
# En la carpeta raíz de tu proyecto
pipenv shell
```

Verás algo como: `(Bussdesk-backend) PS C:\...\Bussdesk-backend>`

### 2. Verificar que .env está configurado

Asegúrate de que tu archivo `.env` tiene:
- La contraseña correcta de MySQL
- Una SECRET_KEY segura

```env
DATABASE_URL=mysql+pymysql://root:TU_PASSWORD_REAL@localhost:3306/bussdesk_db
SECRET_KEY=cambiar_esto_por_algo_super_seguro_123456789
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
CORS_ORIGINS=http://localhost:3000
```

### 3. Ejecutar el servidor

```bash
uvicorn app.main:app --reload
```

**Explicación del comando:**
- `uvicorn`: Servidor ASGI
- `app.main:app`: Busca la variable `app` en `app/main.py`
- `--reload`: Reinicia automáticamente cuando cambias código (solo desarrollo)

### 4. Verificar que funciona

Deberías ver algo como:

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [12345] using WatchFiles
INFO:     Started server process [67890]
INFO:     Waiting for application startup.
✅ Base de datos inicializada
📚 Tablas creadas (si no existían)
INFO:     Application startup complete.
```

**Además verás las consultas SQL que crean las tablas:**

```sql
CREATE TABLE companies (
    id INTEGER NOT NULL AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    ...
    PRIMARY KEY (id)
)

CREATE TABLE users (
    id INTEGER NOT NULL AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL,
    ...
    FOREIGN KEY(company_id) REFERENCES companies (id)
)
```

### 5. Abrir la documentación

Ve a: **http://localhost:8000/docs**

Verás la documentación interactiva de Swagger UI con todos tus endpoints.

---

## Paso 13: Probar los Endpoints

### 🌐 Usando Swagger UI (http://localhost:8000/docs)

#### 1. Registrar un usuario

1. Expande **POST /users/register**
2. Haz clic en **"Try it out"**
3. Escribe el JSON:

```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "securepass123",
  "phone": "+1234567890"
}
```

4. Haz clic en **"Execute"**
5. Verás la respuesta:

```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "phone": "+1234567890",
  "is_active": true,
  "is_company_admin": false,
  "company_id": null,
  "created_at": "2024-12-13T10:30:00"
}
```

#### 2. Login

1. Expande **POST /auth/login/user**
2. Click en **"Try it out"**
3. Escribe:

```json
{
  "email": "john@example.com",
  "password": "securepass123"
}
```

4. Ejecuta y obtendrás:

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

5. **Copia el access_token**

#### 3. Usar endpoints protegidos

1. Haz clic en el botón **"Authorize"** (arriba a la derecha)
2. Pega el token en el campo "Value"
3. Haz clic en **"Authorize"**
4. Ahora puedes usar **GET /users/me**:
   - Expande el endpoint
   - "Try it out"
   - "Execute"
   - Verás tus datos

### 📮 Usando Postman o Thunder Client

#### Registrar usuario

```
POST http://localhost:8000/users/register
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "securepass123",
  "phone": "+1234567890"
}
```

#### Login

```
POST http://localhost:8000/auth/login/user
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "securepass123"
}
```

#### Obtener usuario actual (con token)

```
GET http://localhost:8000/users/me
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

---

## Troubleshooting

### ❌ Error: `Access denied for user 'root'@'localhost'`

**Causa**: Contraseña incorrecta en `.env`

**Solución**:
1. Verifica la contraseña en `.env`
2. Prueba conectarte con MySQL Workbench usando esa contraseña
3. Si no funciona, reinicia MySQL:
   ```bash
   # Windows (como administrador)
   net stop MySQL84
   net start MySQL84
   ```

### ❌ Error: `Unknown database 'bussdesk_db'`

**Causa**: La base de datos no existe

**Solución**:
```sql
-- En MySQL Workbench o Command Line
CREATE DATABASE bussdesk_db 
CHARACTER SET utf8mb4 
COLLATE utf8mb4_unicode_ci;
```

### ❌ Error: `ModuleNotFoundError: No module named 'app'`

**Causa**: Ejecutaste uvicorn desde la carpeta incorrecta

**Solución**:
```bash
# Asegúrate de estar en la carpeta raíz (donde está Pipfile)
cd Bussdesk-backend
pipenv shell
uvicorn app.main:app --reload
```

### ❌ Error: `Could not validate credentials`

**Causa**: Token expirado o inválido

**Solución**:
1. Haz login de nuevo para obtener un nuevo token
2. Verifica que copiaste el token completo
3. Verifica que el header sea: `Authorization: Bearer <token>`

### ❌ Error: `Email already registered`

**Causa**: Ya existe un usuario con ese email

**Solución**:
- Usa otro email, o
- Elimina el usuario existente:
  ```sql
  DELETE FROM users WHERE email = 'john@example.com';
  ```

### ❌ Puerto 8000 ya en uso

**Causa**: Otra aplicación usa el puerto 8000

**Solución**:
```bash
# Usa otro puerto
uvicorn app.main:app --reload --port 8001

# O mata el proceso que usa el puerto 8000
# Windows:
netstat -ano | findstr :8000
taskkill /PID <número_del_proceso> /F

# Linux/Mac:
lsof -ti:8000 | xargs kill -9
```

### ❌ Error: `sqlalchemy.exc.OperationalError`

**Causa**: No puede conectar a MySQL

**Solución**:
1. Verifica que MySQL está corriendo:
   ```bash
   # Windows
   sc query MySQL84
   ```
2. Verifica el puerto en `.env` (debe ser 3306)
3. Verifica el host (debe ser localhost)

---

## 📊 Verificar las Tablas Creadas

Una vez que ejecutes FastAPI, puedes verificar en MySQL:

```sql
USE bussdesk_db;

-- Ver todas las tablas
SHOW TABLES;

-- Ver estructura de tabla users
DESCRIBE users;

-- Ver estructura de tabla companies
DESCRIBE companies;

-- Ver usuarios creados
SELECT * FROM users;

-- Ver compañías creadas
SELECT * FROM companies;
```

---

## 🎉 ¡Felicidades!

Has creado una API REST completa con:

✅ FastAPI (framework web moderno)
✅ SQLAlchemy (ORM para MySQL)
✅ MySQL (base de datos)
✅ JWT (autenticación con tokens)
✅ Bcrypt (hash seguro de contraseñas)
✅ Pydantic (validación de datos)
✅ Documentación automática con Swagger
✅ Estructura modular y escalable
✅ Separación de responsabilidades (routers/services/models)
✅ Manejo de errores
✅ CORS configurado

---

## 🚀 Próximos Pasos

1. **Agregar más funcionalidades**:
   - Editar usuario
   - Eliminar usuario
   - Cambiar contraseña
   - Recuperar contraseña (email)
   - Subir foto de perfil

2. **Mejorar seguridad**:
   - Rate limiting (limitar peticiones)
   - Validación de email (enviar código)
   - Refresh tokens
   - Permisos y roles

3. **Testing**:
   - Pytest para tests unitarios
   - Tests de integración

4. **Deployment**:
   - Docker
   - AWS/Heroku/DigitalOcean
   - CI/CD con GitHub Actions

5. **Monitoreo**:
   - Logs con Loguru
   - Monitoring con Sentry

---

## 📚 Recursos Adicionales

- **Documentación FastAPI**: https://fastapi.tiangolo.com/
- **SQLAlchemy**: https://docs.sqlalchemy.org/
- **Pydantic**: https://docs.pydantic.dev/
- **JWT**: https://jwt.io/
- **MySQL**: https://dev.mysql.com/doc/

---

## 💡 Consejos Finales

1. **Siempre usa entorno virtual** (pipenv shell)
2. **Nunca subas `.env` a Git** (ya está en .gitignore)
3. **Cambia SECRET_KEY en producción** (usa `openssl rand -hex 32`)
4. **Usa echo=False en producción** (en database.py)
5. **Haz backups de tu base de datos**
6. **Lee los logs cuando hay errores** (FastAPI es muy descriptivo)
7. **Usa la documentación /docs** (es tu mejor amigo)

---

**¿Tienes preguntas?** Revisa la sección de Troubleshooting o consulta la documentación oficial de cada tecnología.

**¡Feliz coding!** 🚀💻
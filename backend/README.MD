# Backend - API de reservas

Este backend esta hecho con FastAPI, SQLAlchemy async y PostgreSQL. Expone los endpoints para crear usuarios, iniciar sesion y manejar reservas.

La API corre por defecto en `http://localhost:8000` y el frontend espera encontrarla ahi.

## Requisitos

Antes de empezar necesitas tener instalado:

- Python 3.12 o superior
- PostgreSQL
- `pip`

## 1. Entrar al proyecto

Desde la raiz del repositorio:

```bash
cd backend
```

## 2. Crear y activar el entorno virtual

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Si estas en Windows, el comando de activacion cambia:

```bash
.venv\Scripts\activate
```

## 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

## 4. Crear la base de datos

El proyecto usa PostgreSQL. Puedes crear la base desde terminal:

```bash
createdb banreservas_technical_test
```

Si prefieres hacerlo entrando a `psql`:

```bash
psql -U postgres
```

Dentro de `psql`:

```sql
CREATE DATABASE banreservas_technical_test;
\q
```

## 5. Configurar variables de entorno

Crea o edita el archivo `.env` dentro de la carpeta `backend`.

Ejemplo:

```env
SECRET_KEY=pon_aqui_una_clave_larga_y_segura
DATABASE_URL=postgresql://postgres:tu_password@localhost:5432/banreservas_technical_test
```

Para generar una clave segura para `SECRET_KEY` puedes usar:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Notas:

- `DATABASE_URL` debe apuntar a tu base de datos local.
- Aunque internamente el proyecto usa `asyncpg`, en el `.env` puedes dejar la URL como `postgresql://...`; el codigo la convierte automaticamente a `postgresql+asyncpg://...`.

## 6. Crear las tablas con Alembic

El proyecto ya tiene Alembic configurado. Despues de crear la base de datos y configurar el `.env`, ejecuta:

```bash
alembic upgrade head
```

Esto crea las tablas:

- `users`
- `bookings`

Alembic tambien crea su tabla interna `alembic_version`, que usa para saber que migraciones ya fueron aplicadas.

Si en algun momento necesitas volver atras la ultima migracion:

```bash
alembic downgrade -1
```

Si quieres borrar todo y recrear desde cero, lo mas limpio en desarrollo es eliminar la base, crearla otra vez y volver a correr:

```bash
alembic upgrade head
```

## 7. Ejecutar el backend

```bash
uvicorn src.main:app --reload
```

La API quedara disponible en:

```text
http://localhost:8000
```

La documentacion interactiva de FastAPI queda en:

```text
http://localhost:8000/docs
```

## Endpoints principales

Usuarios:

- `POST /users/create` crea un usuario.
- `POST /users/login` inicia sesion y devuelve un token JWT.

Reservas:

- `GET /bookings/` lista las reservas. Este endpoint es publico.
- `POST /bookings/` crea una reserva. Requiere token.
- `PUT /bookings/{booking_id}` actualiza una reserva. Requiere token.
- `DELETE /bookings/{booking_id}` elimina una reserva. Requiere token.

Para los endpoints protegidos se debe enviar el token asi:

```http
Authorization: Bearer TU_TOKEN
```

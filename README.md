# BuyFlow

[![Validate BuyFlow](https://github.com/alinge20/buyflow/actions/workflows/ci.yml/badge.svg)](https://github.com/alinge20/buyflow/actions/workflows/ci.yml)

Plataforma centralizada para la reventa inteligente de productos en múltiples marketplaces. Monorepo con backend FastAPI y app móvil Expo.

## Estructura

```
backend/   # API FastAPI + dominio hexagonal
frontend/  # App React Native Expo
```

## Requisitos

- Python 3.12
- Node.js 18+
- Docker / Docker Compose

## Configuración rápida

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
cd backend
alembic upgrade head
python scripts/seed.py
uvicorn app.main:app --reload
```

Para la app móvil:

```bash
cd frontend
npm install
npx expo start --web
```

### Docker Compose

```bash
make dev
```

Esto levanta Redis, la API y la app Expo (modo web).

## Variables de entorno

Copiar `.env.example` como `.env` para desarrollo local y definir:

- `DATABASE_URL`
- `SECRET_KEY`
- `CORS_ORIGINS`
- `ACCESS_TOKEN_EXPIRE_MINUTES`

El archivo `.env` nunca se publica. Antes de producción, usa una `SECRET_KEY`
aleatoria, una base de datos gestionada y una lista explícita de dominios en
`CORS_ORIGINS`; la aplicación rechaza la clave y el CORS inseguros cuando
`ENVIRONMENT=production`.

## Endpoints principales

- `POST /auth/register`
- `POST /auth/login`
- `GET /productos`
- `POST /carrito/checkout`
- `POST /integraciones/{tienda}/import`
- `GET /pricing/commission-rules`

Generar OpenAPI:

```bash
make openapi
```

## Pruebas

```bash
make tests
```

## Observabilidad

- Logs estructurados con Structlog
- Integración opcional con OpenTelemetry via `OPENTELEMETRY_ENDPOINT`

## Arquitectura

- Hexagonal con repositorios SQLAlchemy
- Adapters por marketplace (mock incluidos)
- Motor de comisiones con reglas configurables
- Seeds iniciales basados en el esquema entregado (contraseñas hash con bcrypt)

## Seguridad

- Autenticación JWT (OAuth2 Password flow)
- Hash de contraseñas con bcrypt
- Tokenización simulada para métodos de pago
- Middleware CORS configurable

## Scripts útiles

- `backend/scripts/seed.py`: pobla la base con datos de ejemplo
- `backend/scripts/generate_openapi.py`: exporta la especificación OpenAPI a JSON

## Estado actual

Esta versión inicial expone los endpoints críticos, integra adapters mock y provee pantallas base en Expo para validar el flujo extremo a extremo.

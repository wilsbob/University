from fastapi import FastAPI
from app.core.config import settings
from app.core.firebase import init_firebase
from app.api.v1.routes import auth, products, health
from app.api.v1.routes import categories # agregar import
app = FastAPI(
title=settings.APP_NAME,
version=settings.APP_VERSION,
description='API REST para sistema de restaurante'
)
# Inicializar Firebase al arrancar
init_firebase()
# Registrar rutas
app.include_router(categories.router, prefix='/api/v1')
app.include_router(health.router, prefix='/api/v1')
app.include_router(auth.router, prefix='/api/v1')
app.include_router(products.router, prefix='/api/v1')
@app.get('/')
def root():
    return {'message': 'Backend de restaurante activo', 'version': settings.APP_VERSION}
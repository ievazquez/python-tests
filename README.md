# Integración con Google Sheets API en Python

Este proyecto proporciona un script en Python para interactuar con Google Sheets API, permitiendo leer, escribir y manipular hojas de cálculo de Google.

## Características

- ✅ Leer datos de hojas de cálculo
- ✅ Escribir datos en hojas de cálculo
- ✅ Agregar datos al final de una hoja
- ✅ Limpiar rangos de celdas
- ✅ Crear nuevas hojas de cálculo
- ✅ Autenticación OAuth 2.0

## Requisitos Previos

- Python 3.7 o superior
- Una cuenta de Google
- Acceso a Google Cloud Console

## Configuración Inicial

### 1. Habilitar Google Sheets API

1. Ve a [Google Cloud Console](https://console.cloud.google.com/)
2. Crea un nuevo proyecto o selecciona uno existente
3. Ve a "APIs y servicios" > "Biblioteca"
4. Busca "Google Sheets API" y habilítala
5. Ve a "APIs y servicios" > "Credenciales"

### 2. Crear Credenciales OAuth 2.0

1. Haz clic en "Crear credenciales" > "ID de cliente de OAuth"
2. Si es la primera vez, configura la pantalla de consentimiento:
   - Selecciona "Externo" y haz clic en "Crear"
   - Completa la información requerida (nombre de la aplicación, correo electrónico)
   - Agrega los scopes necesarios
3. Tipo de aplicación: "Aplicación de escritorio"
4. Dale un nombre a tus credenciales
5. Descarga el archivo JSON de credenciales
6. Renombra el archivo descargado a `credentials.json` y colócalo en el directorio del proyecto

### 3. Instalación de Dependencias

```bash
# Crear un entorno virtual (recomendado)
python -m venv venv

# Activar el entorno virtual
# En Windows:
venv\Scripts\activate
# En Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

## Uso

### Ejemplo Básico

```python
from google_sheets_integration import GoogleSheetsClient

# Inicializar el cliente
client = GoogleSheetsClient()

# ID de tu hoja de cálculo (de la URL)
SPREADSHEET_ID = 'tu_spreadsheet_id_aqui'

# Leer datos
valores = client.read_values(SPREADSHEET_ID, 'Hoja1!A1:D10')
for fila in valores:
    print(fila)

# Escribir datos
datos = [
    ['Nombre', 'Edad', 'Ciudad'],
    ['Juan', 25, 'Madrid'],
    ['María', 30, 'Barcelona']
]
client.write_values(SPREADSHEET_ID, 'Hoja1!A1', datos)

# Agregar datos al final
nuevos_datos = [['Carlos', 28, 'Valencia']]
client.append_values(SPREADSHEET_ID, 'Hoja1!A:C', nuevos_datos)
```

### Obtener el ID de la Hoja de Cálculo

El ID de la hoja de cálculo se encuentra en la URL:
```
https://docs.google.com/spreadsheets/d/SPREADSHEET_ID/edit
```

### Ejecutar el Script de Ejemplo

```bash
python google_sheets_integration.py
```

En la primera ejecución, se abrirá un navegador para autorizar la aplicación. Después de autorizar, se creará un archivo `token.json` que guardará tus credenciales para futuras ejecuciones.

## Métodos Disponibles

### `read_values(spreadsheet_id, range_name)`
Lee valores de un rango específico.

**Parámetros:**
- `spreadsheet_id`: ID de la hoja de cálculo
- `range_name`: Rango a leer (ej: 'Hoja1!A1:D10')

**Retorna:** Lista de listas con los valores

### `write_values(spreadsheet_id, range_name, values)`
Escribe valores en un rango específico.

**Parámetros:**
- `spreadsheet_id`: ID de la hoja de cálculo
- `range_name`: Rango donde escribir (ej: 'Hoja1!A1')
- `values`: Lista de listas con los valores a escribir

**Retorna:** Número de celdas actualizadas

### `append_values(spreadsheet_id, range_name, values)`
Agrega valores al final de la hoja.

**Parámetros:**
- `spreadsheet_id`: ID de la hoja de cálculo
- `range_name`: Rango donde agregar (ej: 'Hoja1!A:D')
- `values`: Lista de listas con los valores a agregar

**Retorna:** Número de filas agregadas

### `clear_values(spreadsheet_id, range_name)`
Limpia valores de un rango.

**Parámetros:**
- `spreadsheet_id`: ID de la hoja de cálculo
- `range_name`: Rango a limpiar (ej: 'Hoja1!A1:D10')

**Retorna:** Rango limpiado

### `create_spreadsheet(title)`
Crea una nueva hoja de cálculo.

**Parámetros:**
- `title`: Título de la nueva hoja de cálculo

**Retorna:** ID de la hoja de cálculo creada

## Seguridad

⚠️ **IMPORTANTE:** Los archivos `credentials.json` y `token.json` contienen información sensible.

- Nunca compartas estos archivos
- No los subas a repositorios públicos (ya están en `.gitignore`)
- Mantén tus credenciales seguras

## Solución de Problemas

### Error: "credentials.json no encontrado"
Asegúrate de haber descargado las credenciales desde Google Cloud Console y de que el archivo esté en el directorio del proyecto.

### Error de autenticación
1. Elimina el archivo `token.json`
2. Ejecuta el script nuevamente
3. Completa el proceso de autenticación en el navegador

### Error: "API not enabled"
Verifica que hayas habilitado Google Sheets API en Google Cloud Console.

## Recursos Adicionales

- [Documentación oficial de Google Sheets API](https://developers.google.com/sheets/api)
- [Guía de Python para Google Sheets API](https://developers.google.com/sheets/api/quickstart/python)
- [Referencia de la API](https://developers.google.com/sheets/api/reference/rest)

## Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

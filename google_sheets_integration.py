"""
Script de integración con Google Sheets API
Permite leer y escribir datos en hojas de cálculo de Google Sheets
"""

import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google.oauth2.service_account import Credentials as ServiceAccountCredentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Si modificas estos alcances, elimina el archivo token.json
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

class GoogleSheetsClient:
    """Cliente para interactuar con Google Sheets API"""

    def __init__(self, credentials_file='credentials.json', token_file='token.json'):
        """
        Inicializa el cliente de Google Sheets

        Args:
            credentials_file: Ruta al archivo de credenciales de OAuth 2.0
            token_file: Ruta al archivo de token de autenticación
        """
        self.credentials_file = credentials_file
        self.token_file = token_file
        self.creds = None
        self.service = None
        self._authenticate()

    def _authenticate(self):
        """Autenticación con Google Sheets API"""
        # El archivo token.json almacena los tokens de acceso y actualización
        if os.path.exists(self.token_file):
            self.creds = Credentials.from_authorized_user_file(self.token_file, SCOPES)

        # Si no hay credenciales válidas, solicita al usuario que inicie sesión
        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                self.creds.refresh(Request())
            else:
                if not os.path.exists(self.credentials_file):
                    raise FileNotFoundError(
                        f"No se encontró el archivo de credenciales: {self.credentials_file}\n"
                        "Por favor, descarga las credenciales desde Google Cloud Console"
                    )
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_file, SCOPES)
                self.creds = flow.run_local_server(port=0)

            # Guarda las credenciales para la próxima ejecución
            with open(self.token_file, 'w') as token:
                token.write(self.creds.to_json())

        # Crea el servicio de Google Sheets
        self.service = build('sheets', 'v4', credentials=self.creds)

    def read_values(self, spreadsheet_id, range_name):
        """
        Lee valores de una hoja de cálculo

        Args:
            spreadsheet_id: ID de la hoja de cálculo
            range_name: Rango a leer (ej: 'Hoja1!A1:D10')

        Returns:
            Lista de listas con los valores leídos
        """
        try:
            sheet = self.service.spreadsheets()
            result = sheet.values().get(
                spreadsheetId=spreadsheet_id,
                range=range_name
            ).execute()
            values = result.get('values', [])

            if not values:
                print('No se encontraron datos.')
                return []

            return values

        except HttpError as err:
            print(f'Error al leer datos: {err}')
            return []

    def write_values(self, spreadsheet_id, range_name, values, value_input_option='USER_ENTERED'):
        """
        Escribe valores en una hoja de cálculo

        Args:
            spreadsheet_id: ID de la hoja de cálculo
            range_name: Rango donde escribir (ej: 'Hoja1!A1')
            values: Lista de listas con los valores a escribir
            value_input_option: Cómo interpretar los datos ('RAW' o 'USER_ENTERED')

        Returns:
            Número de celdas actualizadas
        """
        try:
            sheet = self.service.spreadsheets()
            body = {'values': values}

            result = sheet.values().update(
                spreadsheetId=spreadsheet_id,
                range=range_name,
                valueInputOption=value_input_option,
                body=body
            ).execute()

            updated_cells = result.get('updatedCells', 0)
            print(f'{updated_cells} celdas actualizadas.')
            return updated_cells

        except HttpError as err:
            print(f'Error al escribir datos: {err}')
            return 0

    def append_values(self, spreadsheet_id, range_name, values, value_input_option='USER_ENTERED'):
        """
        Agrega valores al final de una hoja de cálculo

        Args:
            spreadsheet_id: ID de la hoja de cálculo
            range_name: Rango donde agregar (ej: 'Hoja1!A:D')
            values: Lista de listas con los valores a agregar
            value_input_option: Cómo interpretar los datos ('RAW' o 'USER_ENTERED')

        Returns:
            Número de filas agregadas
        """
        try:
            sheet = self.service.spreadsheets()
            body = {'values': values}

            result = sheet.values().append(
                spreadsheetId=spreadsheet_id,
                range=range_name,
                valueInputOption=value_input_option,
                insertDataOption='INSERT_ROWS',
                body=body
            ).execute()

            updates = result.get('updates', {})
            updated_rows = updates.get('updatedRows', 0)
            print(f'{updated_rows} filas agregadas.')
            return updated_rows

        except HttpError as err:
            print(f'Error al agregar datos: {err}')
            return 0

    def clear_values(self, spreadsheet_id, range_name):
        """
        Limpia valores de un rango

        Args:
            spreadsheet_id: ID de la hoja de cálculo
            range_name: Rango a limpiar (ej: 'Hoja1!A1:D10')

        Returns:
            Rango limpiado
        """
        try:
            sheet = self.service.spreadsheets()
            result = sheet.values().clear(
                spreadsheetId=spreadsheet_id,
                range=range_name
            ).execute()

            print(f'Rango limpiado: {result.get("clearedRange", "")}')
            return result.get('clearedRange', '')

        except HttpError as err:
            print(f'Error al limpiar datos: {err}')
            return ''

    def create_spreadsheet(self, title):
        """
        Crea una nueva hoja de cálculo

        Args:
            title: Título de la nueva hoja de cálculo

        Returns:
            ID de la hoja de cálculo creada
        """
        try:
            spreadsheet = {
                'properties': {
                    'title': title
                }
            }
            spreadsheet = self.service.spreadsheets().create(
                body=spreadsheet,
                fields='spreadsheetId'
            ).execute()

            spreadsheet_id = spreadsheet.get('spreadsheetId')
            print(f'Hoja de cálculo creada con ID: {spreadsheet_id}')
            return spreadsheet_id

        except HttpError as err:
            print(f'Error al crear hoja de cálculo: {err}')
            return None


def ejemplo_uso():
    """Ejemplo de uso del cliente de Google Sheets"""

    # Inicializar el cliente
    print("Inicializando cliente de Google Sheets...")
    client = GoogleSheetsClient()

    # ID de tu hoja de cálculo (puedes obtenerlo de la URL)
    # https://docs.google.com/spreadsheets/d/SPREADSHEET_ID/edit
    SPREADSHEET_ID = 'TU_SPREADSHEET_ID_AQUI'

    # Ejemplo 1: Crear una nueva hoja de cálculo
    print("\n=== Crear nueva hoja de cálculo ===")
    # nuevo_id = client.create_spreadsheet('Mi Hoja de Prueba')
    # print(f"Nueva hoja creada: https://docs.google.com/spreadsheets/d/{nuevo_id}")

    # Ejemplo 2: Escribir datos
    print("\n=== Escribir datos ===")
    datos_ejemplo = [
        ['Nombre', 'Edad', 'Ciudad'],
        ['Juan', 25, 'Madrid'],
        ['María', 30, 'Barcelona'],
        ['Carlos', 28, 'Valencia']
    ]
    # client.write_values(SPREADSHEET_ID, 'Hoja1!A1', datos_ejemplo)

    # Ejemplo 3: Leer datos
    print("\n=== Leer datos ===")
    # valores = client.read_values(SPREADSHEET_ID, 'Hoja1!A1:C4')
    # for fila in valores:
    #     print(fila)

    # Ejemplo 4: Agregar datos al final
    print("\n=== Agregar datos ===")
    nuevos_datos = [
        ['Ana', 22, 'Sevilla']
    ]
    # client.append_values(SPREADSHEET_ID, 'Hoja1!A:C', nuevos_datos)

    # Ejemplo 5: Limpiar rango
    print("\n=== Limpiar rango ===")
    # client.clear_values(SPREADSHEET_ID, 'Hoja1!A1:C10')

    print("\nPara usar los ejemplos, descomenta las líneas y agrega tu SPREADSHEET_ID")


if __name__ == '__main__':
    ejemplo_uso()

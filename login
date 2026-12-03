SIMULACION: respuesta de ejemplo; no se inicio una sesion real.
La ruta /customer/login de la plantilla ExpressBookReviews requiere implementacion.
El token es un marcador de posicion y no es valido.

Comando cURL:
curl.exe -X POST "http://localhost:5000/customer/login" -H "Content-Type: application/json" --data-raw '{"username":"demo_user","password":"demo_pass_123"}'

Salida simulada:
{
  "message": "User successfully logged in",
  "accessToken": "SIMULATED_ACCESS_TOKEN_NOT_VALID"
}

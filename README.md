# Juego del ahorcado en Python

El jugador tiene seis intentos para descubrir una palabra secreta.
Cada letra incorrecta resta un intento. Las letras repetidas y las
entradas inválidas no consumen intentos.

Para jugar, abre `AHORCADO PRO.py` en IDLE y selecciona **Run → Run Module**.

## Diagrama de flujo

```mermaid
flowchart TD
    A([Inicio]) --> B["Elegir palabra e iniciar con 6 intentos"]
    B --> C{"¿Quedan intentos?"}
    C -->|No| D["Mostrar derrota y revelar la palabra"]
    C -->|Sí| E["Mostrar progreso e intentos restantes"]
    E --> F{"¿Se descubrió toda la palabra?"}
    F -->|Sí| G["Mostrar victoria"]
    F -->|No| H["Pedir una letra"]
    H --> I{"¿Es una letra válida y nueva?"}
    I -->|No| J["Mostrar aviso"]
    J --> C
    I -->|Sí| K["Registrar la letra"]
    K --> L{"¿Está en la palabra?"}
    L -->|Sí| C
    L -->|No| M["Restar un intento y avisar"]
    M --> C
    D --> N([Fin])
    G --> N
```

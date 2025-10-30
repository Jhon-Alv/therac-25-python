import os
import time
from simulador_logica import TheracMaquinaSegura, DATA_ENTRY, BEAM_READY, X_RAY, ELECTRON

def limpiar_pantalla():
    """Limpia la pantalla de la terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_pantalla_operador(maquina, mensaje_temporal=""):
    """Dibuja la interfaz de operador en la consola."""
    limpiar_pantalla()
    print("==================================================")
    print("==      SIMULADOR DE TERMINAL THERAC-25       ==")
    print("==             (Versión Segura)             ==")
    print("==================================================")
    print(f"\n ESTADO: {maquina.mode}")
    print("--------------------------------------------------")
    print(f" 1. Tipo de Rayo (UI): {maquina.actualbeam}")
    nombre_a_mostrar = maquina.patient_name if maquina.patient_name else "NO INGRESADO"
    print(f" 2. Paciente:          {nombre_a_mostrar}")
    print("--------------------------------------------------")

    if maquina.mode == BEAM_READY:
        print("\n [LED VERDE ENCENDIDO]: ¡SISTEMA LISTO PARA DISPARAR!")
    else:
        print("\n [LED ROJO ENCENDIDO]: Ingrese y valide parámetros.")

    if mensaje_temporal:
        print(f"\n >>> {mensaje_temporal} <<<")

    print("\n==================================================")
    print(" COMANDOS DISPONIBLES:")
    print("  [E] - Seleccionar ELECTRON    [X] - Seleccionar X-RAY")
    print("  [N] - Ingresar Nombre         [V] - Validar Parámetros")
    print("  [B] - ¡DISPARAR RAYO!         [Q] - Salir")
    print("==================================================")

if __name__ == "__main__":
    
    mi_therac = TheracMaquinaSegura()
    mensaje = ""

    while True:
        mostrar_pantalla_operador(mi_therac, mensaje)
        mensaje = ""
        
        comando = input(" Ingrese comando: ").strip().upper()

        if comando == 'Q':
            print("Apagando simulador...")
            break
        elif comando == 'E':
            mensaje = mi_therac.set_beam_type(ELECTRON)
        elif comando == 'X':
            mensaje = mi_therac.set_beam_type(X_RAY)
        elif comando == 'N':
            nombre = input(" >> Ingrese el nombre del paciente y presione Enter: ")
            if nombre:
                mensaje = mi_therac.set_patient_name(nombre)
            else:
                mensaje = "Cancelado. No se ingresó nombre."
        elif comando == 'V':
            mensaje = mi_therac.validate_params()
        elif comando == 'B':
            mensaje_disparo = mi_therac.fire_beam()
            
            if "COMPLETADO" in mensaje_disparo:
                mostrar_pantalla_operador(mi_therac, "¡DISPARANDO!")
                time.sleep(3)
                mensaje = mensaje_disparo
                mostrar_pantalla_operador(mi_therac, mensaje)
                print("\n...Sistema reseteado para próximo paciente. Presione Enter...")
                input()
                mensaje = ""
            else:
                mensaje = mensaje_disparo
        
        else:
            mensaje = "ERROR: Comando no reconocido."
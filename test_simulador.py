from simulador_logica import TheracMaquinaSegura, DATA_ENTRY, BEAM_READY, X_RAY, ELECTRON

def test_flujo_normal_exitoso():
    """Prueba el "camino feliz": un tratamiento de electrones simple."""
    print("\n--- TEST: Flujo Normal (Electron) ---")
    maquina = TheracMaquinaSegura()
    
    maquina.set_patient_name("Paciente de Prueba")
    maquina.set_beam_type(ELECTRON)
    maquina.validate_params()       
    resultado = maquina.fire_beam() 
    
    assert "TRATAMIENTO COMPLETADO" in resultado
    assert maquina.mode == DATA_ENTRY 

def test_flujo_rayos_x():
    """Prueba el "camino feliz" con Rayos X."""
    print("\n--- TEST: Flujo Normal (X-Ray) ---")
    maquina = TheracMaquinaSegura()
    
    maquina.set_patient_name("Paciente de Prueba")
    maquina.set_beam_type(X_RAY)
    maquina.validate_params()
    resultado = maquina.fire_beam()
    
    assert resultado == f"TRATAMIENTO COMPLETADO ({X_RAY})"
    assert maquina.mode == DATA_ENTRY
    
def test_disparo_sin_validar_falla_segura():
    """Prueba que disparar sin validar resulta en un error seguro (Malfunc 13)."""
    print("\n--- TEST: Disparo sin Validar ---")
    maquina = TheracMaquinaSegura()
    
    maquina.set_patient_name("Paciente de Prueba")
    maquina.set_beam_type(X_RAY)
    
    resultado = maquina.fire_beam()
    assert "MALFUNC 13" in resultado

def test_LA_PRUEBA_DEL_BUG_es_segura():
    """    
    Replicamos la secuencia exacta que causaba el Malfunction 54:
    1. Preparar la máquina y Validar (BEAM_READY)
    2. Cambiar el rayo (el "paso rápido" del bug)
    3. Disparar
    
    Verificamos que nuestra lógica "Fail-Safe" previene la sobredosis.
    """
    print("\n--- TEST: (BUG) Secuencia Rápida es SEGURA ---")
    
    maquina = TheracMaquinaSegura()
    maquina.set_patient_name("Paciente de Prueba")
    maquina.set_beam_type(ELECTRON)
    maquina.validate_params()
    
    assert maquina.mode == BEAM_READY
    assert maquina.beam == ELECTRON
    
    print(">> (El operador comete el 'paso rápido' y cambia a X-RAY...)")
    maquina.set_beam_type(X_RAY)
    
    print(">> (Verificando que la máquina detectó el cambio...)")
    assert maquina.mode == DATA_ENTRY
    
    resultado = maquina.fire_beam()
    
    print(">> (Verificando que el disparo fue seguro...)")
    assert "MALFUNC 13" in resultado
    assert "ERROR INTERNO" not in resultado
    print(">> PRUEBA SUPERADA: ¡El Malfunction 54 ha sido prevenido!")
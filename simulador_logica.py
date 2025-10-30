DATA_ENTRY = "DATA_ENTRY"
BEAM_READY = "BEAM_READY"
X_RAY = "X_RAY"
ELECTRON = "ELECTRON"

class TheracMaquinaSegura:
    """
    Simula la lógica del Therac-25 con una "máquina de estados segura".
    El principio de diseño "Fail-Safe" previene el bug.
    """
    
    def __init__(self):
        self.actualbeam = ELECTRON
        self.beam = ELECTRON
        self.mode = DATA_ENTRY
        self.patient_name = "" 
    
    def _reset_validation(self):
        """
        *** LA CORRECCIÓN DEL BUG (DISEÑO SEGURO) ESTÁ AQUÍ ***
        
        Si la máquina estaba "LISTA", cualquier cambio
        de parámetro la regresa a "DATA_ENTRY".
        """
        self.mode = DATA_ENTRY

    def set_beam_type(self, beam_type):
        """El operador selecciona E o X."""
        if beam_type == ELECTRON or beam_type == X_RAY:
            self.actualbeam = beam_type
            self._reset_validation()
            return f"Tipo de rayo seleccionado: {beam_type}"
        return "ERROR: Tipo de rayo no válido."

    def set_patient_name(self, name_from_terminal):
        """El operador ingresa el nombre."""
        self.patient_name = name_from_terminal
        self._reset_validation()
        return f"Paciente fijado: {self.patient_name}"

    def validate_params(self):
        """El operador presiona 'Validar'."""
        if not self.patient_name: 
            return "ERROR: Debe ingresar nombre de paciente primero."
        
        self.mode = BEAM_READY
        
        self.beam = self.actualbeam
        return f"¡SISTEMA LISTO! (Fijado en {self.beam})"

    def fire_beam(self):
        """El operador presiona 'Disparar'."""
        
        if self.mode != BEAM_READY:
            return "¡FALLA SEGURA! MALFUNC 13 (Datos incompletos o no validados)"
        
        if self.actualbeam != self.beam:
            self._reset_machine()
            return "¡ERROR INTERNO FATAL! Estados desincronizados."

        tratamiento = f"TRATAMIENTO COMPLETADO ({self.beam})"

        self._reset_machine()
        return tratamiento
    
    def _reset_machine(self):
        """Resetea la máquina para el próximo paciente."""
        self.actualbeam = ELECTRON
        self.beam = ELECTRON
        self.mode = DATA_ENTRY
        self.patient_name = ""
import sqlite3
import os
from datetime import datetime

DATA_ENTRY = "DATA_ENTRY"
BEAM_READY = "BEAM_READY"
X_RAY = "X_RAY"
ELECTRON = "ELECTRON"
DB_PATH = "logs/logs.db"

class TheracMaquinaSegura:
    
    def __init__(self):
        self.actualbeam = ELECTRON
        self.beam = ELECTRON
        self.mode = DATA_ENTRY
        self.patient_name = ""
        
        # --- Configuración de la Base de Datos ---
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
        self.conn = sqlite3.connect(DB_PATH)
        self._init_db()

    def _init_db(self):
        cursor = self.conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS event_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            event_type TEXT NOT NULL,
            status TEXT NOT NULL,
            reason TEXT
        );
        """)
        self.conn.commit()
    
    def _log_event(self, event_type, success, reason):
        
        status_text = "ÉXITO" if success else "FALLO"

        timestamp = datetime.now().isoformat()
        cursor = self.conn.cursor()
        
        cursor.execute(
            "INSERT INTO event_logs (timestamp, event_type, status, reason) VALUES (?, ?, ?, ?)",
            (timestamp, event_type, status_text, reason)
        )
        
        self.conn.commit()

    def _reset_validation(self):
        self.mode = DATA_ENTRY

    def set_beam_type(self, beam_type):
        if beam_type == ELECTRON or beam_type == X_RAY:
            self.actualbeam = beam_type
            self._reset_validation()
            return f"Tipo de rayo seleccionado: {beam_type}"
        return "ERROR: Tipo de rayo no válido."

    def set_patient_name(self, name_from_terminal):
        self.patient_name = name_from_terminal
        self._reset_validation()
        return f"Paciente fijado: {self.patient_name}"

    def validate_params(self):
        if not self.patient_name:
            msg = "ERROR: Debe ingresar nombre de paciente primero."
            self._log_event("VALIDATE", False, msg)
            return msg
        
        self.mode = BEAM_READY
        self.beam = self.actualbeam
        msg = f"¡SISTEMA LISTO! (Fijado en {self.beam})"
        self._log_event("VALIDATE", True, msg)
        return msg

    def fire_beam(self):
        
        if self.mode != BEAM_READY:
            msg = "¡FALLA SEGURA! MALFUNC 13 (Datos incompletos o no validados)"
            self._log_event("FIRE_BEAM", False, msg)
            self._reset_machine_state() # Resetea después de la falla
            return msg
        
        if self.actualbeam != self.beam:
            msg = "¡ERROR INTERNO FATAL! Estados desincronizados."
            self._log_event("FIRE_BEAM", False, msg)
            self._reset_machine_state()
            return msg
        
        msg = f"TRATAMIENTO COMPLETADO ({self.beam})"
        self._log_event("FIRE_BEAM", True, msg)
        self._reset_machine_state()
        return msg
    
    def _reset_machine_state(self):
        """Resetea la máquina para el próximo paciente."""
        self.actualbeam = ELECTRON
        self.beam = ELECTRON
        self.mode = DATA_ENTRY
        self.patient_name = ""
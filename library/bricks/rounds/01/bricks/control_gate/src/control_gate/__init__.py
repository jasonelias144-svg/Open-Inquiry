"""Control-gated schema routing for typed attention."""
from .control_state import extract_control_state
from .gate import ControlGate, GateOutput

__all__ = ["extract_control_state", "ControlGate", "GateOutput"]

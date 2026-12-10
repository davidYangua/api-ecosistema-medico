// =========================================================
// @sandy/contratos · Esquemas REST y Eventos WebSocket (B2)
// =========================================================

export type RolUsuario = "residente" | "cuidador" | "familiar" | "administrador";
export type SeveridadAlerta = "baja" | "media" | "alta" | "critica";
export type EstadoAlerta = "activa" | "atendida" | "resuelta";
export type TipoTestClinico = "GDS-15" | "Pfeiffer";

export interface Residente {
  id: string;
  nombre: string;
  edad: number;
  habitacion: string;
  preferencias_voz: {
    velocidad: number;
    tono: "calido" | "neutro";
  };
  activo: boolean;
}

export interface Usuario {
  id: string;
  nombre: string;
  email: string;
  rol: RolUsuario;
  residentes_asignados_ids: string[];
}

export interface EventoAgenda {
  id: string;
  residente_id: string;
  titulo: string;
  categoria: "medicacion" | "actividad" | "cita" | "hidratacion";
  hora_programada: string;
  dosis?: string;
  completado: boolean;
}

export interface Alerta {
  id: string;
  residente_id: string;
  tipo: "sos" | "caida" | "medicacion_omitida" | "signo_anomalo" | "inactividad";
  severidad: SeveridadAlerta;
  estado: EstadoAlerta;
  mensaje: string;
  creada_en: string;
}

export interface SignoVital {
  id: string;
  residente_id: string;
  frecuencia_cardiaca_bpm: number;
  presion_sistolica: number;
  presion_diastolica: number;
  saturacion_oxigeno: number;
  temperatura_c: number;
  registrado_en: string;
}

export interface EvaluacionTest {
  id: string;
  residente_id: string;
  tipo_test: TipoTestClinico;
  puntaje: number;
  puntaje_maximo: number;
  interpretacion: string;
  realizado_en: string;
}

export interface Dispositivo {
  id: string;
  nombre: string;
  tipo: "tablet" | "sensor_presencia" | "luz_inteligente" | "robot_humanoide";
  ubicacion: string;
  en_linea: boolean;
  bateria_porcentaje?: number;
  ultima_conexion: string;
}

export interface Consentimiento {
  id: string;
  residente_id: string;
  otorgado_por_usuario_id: string;
  alcance: "monitoreo_vital" | "asistente_voz" | "evaluaciones_cognitivas" | "notificaciones_familia";
  otorgado: boolean;
  actualizado_en: string;
}

// =========================================================
// Eventos WebSocket en tiempo real (RNF-LAT-2 / Cerebro)
// =========================================================

export type EventoWebSocketHub =
  | {
      evento: "alerta.creada";
      timestamp: string;
      payload: Alerta;
    }
  | {
      evento: "alerta.actualizada";
      timestamp: string;
      payload: { id: string; estado: EstadoAlerta };
    }
  | {
      evento: "agenda.recordatorio";
      timestamp: string;
      payload: EventoAgenda;
    }
  | {
      evento: "signos_vitales.registrado";
      timestamp: string;
      payload: SignoVital;
    }
  | {
      evento: "dispositivo.estado_cambiado";
      timestamp: string;
      payload: { id: string; en_linea: boolean; ultima_conexion: string };
    }
  | {
      evento: "cerebro.intencion_detectada";
      timestamp: string;
      payload: {
        residente_id: string;
        texto_usuario: string;
        intencion: "pedir_ayuda" | "consultar_agenda" | "domotica" | "conversacion" | "iniciar_test";
        confianza: number;
      };
    };
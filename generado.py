#!/usr/bin/env python3
# =============================================================================
# AGENCIA CIENTÍFICA CLASIFICADA — DIVISIÓN DE NEURO-INTEGRACIÓN TÁCTICA
# Simulador de Sincronización Neuronal v3.7.1
# ARQUITECTO DE SISTEMAS: [REDACTED]
# NIVEL DE ACCESO: OMEGA-VERMELHO
# =============================================================================
# ADVERTENCIA: Este sistema opera con parámetros no lineales.
# Valores > 100% pueden desencadenar modos de cascada neural.
# No operar sin supervisión de Nivel 5.
# =============================================================================

import tkinter as tk
from tkinter import messagebox
import math
import random
from datetime import datetime

# =============================================================================
# MOTOR DE CÁLCULO NO LINEAL
# =============================================================================

class NeuralSyncEngine:
    """
    Motor de cálculo no lineal para la Tasa de Sincronización Neuronal.
    Aplica la fórmula: (Pulsos * 0.8) + (Profundidad ** 1.2) / 10
    Clasifica el riesgo en 5 niveles de alerta operativa.
    """

    RISK_THRESHOLDS = {
        "ESTABLE":       (0, 60),
        "MODERADO":      (60, 80),
        "ELEVADO":       (80, 100),
        "CRÍTICO":       (100, 130),
        "MODO BERSERK":  (130, float('inf')),
    }

    @classmethod
    def calcular_tasa(cls, pulsos: float, profundidad: float) -> float:
        """
        Aplica la fórmula no lineal de sincronización.
        Retorna el porcentaje de sincronización (puede exceder 100%).
        """
        tasa = (pulsos * 0.8) + (profundidad ** 1.2) / 10
        return round(tasa, 1)

    @classmethod
    def evaluar_riesgo(cls, tasa: float) -> dict:
        """
        Evalúa el nivel de riesgo basado en la tasa de sincronización.
        Retorna diccionario con nivel, color, mensaje y estado de alerta.
        """
        for nivel, (min_val, max_val) in cls.RISK_THRESHOLDS.items():
            if min_val <= tasa < max_val:
                return cls._generar_informe(nivel, tasa)
        return cls._generar_informe("MODO BERSERK", tasa)

    @classmethod
    def _generar_informe(cls, nivel: str, tasa: float) -> dict:
        informes = {
            "ESTABLE": {
                "color": "#00ff88",
                "fondo": "#0a2a1a",
                "borde": "#00ff88",
                "mensaje": f"Sincronización: {tasa}% — CONEXIÓN ESTABLE. Piloto apto para despliegue.",
                "alerta": False,
                "icono": "●",
            },
            "MODERADO": {
                "color": "#88ccff",
                "fondo": "#0a1a2a",
                "borde": "#88ccff",
                "mensaje": f"Sincronización: {tasa}% — NIVEL MODERADO. Monitoreo continuo requerido.",
                "alerta": False,
                "icono": "◐",
            },
            "ELEVADO": {
                "color": "#ffaa00",
                "fondo": "#2a1a0a",
                "borde": "#ff6600",
                "mensaje": f"Sincronización: {tasa}% — ADVERTENCIA: Nivel elevado. Preparar protocolo de contención.",
                "alerta": True,
                "icono": "⚠",
            },
            "CRÍTICO": {
                "color": "#ff4400",
                "fondo": "#2a0a0a",
                "borde": "#ff2200",
                "mensaje": f"Sincronización: {tasa}% — ADVERTENCIA: Riesgo crítico de sobrecarga neural.",
                "alerta": True,
                "icono": "⛔",
            },
            "MODO BERSERK": {
                "color": "#ff0000",
                "fondo": "#1a0000",
                "borde": "#ff0000",
                "mensaje": f"Sincronización: {tasa}% — ADVERTENCIA: Riesgo crítico de Modo Berserk.",
                "alerta": True,
                "icono": "☠",
            },
        }
        informe = informes.get(nivel, informes["ESTABLE"])
        informe["nivel"] = nivel
        informe["tasa"] = tasa
        return informe


# =============================================================================
# INTERFAZ DEL PANEL CENTRAL
# =============================================================================

class NeuralSyncPanel:
    """
    Interfaz gráfica del Panel Central de Sincronización.
    Gestiona animaciones, visualización de datos y controles del operador.
    """

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("⚡ NEURAL SYNC SIMULATOR v3.7.1 — ACCESO CLASIFICADO ⚡")
        self.root.geometry("820x680")
        self.root.resizable(False, False)
        self.root.configure(bg="#0d0d0d")

        # Estado del sistema
        self.animaciones_activas = []
        self.pulso_activo = False
        self.calc_realizado = False
        self.tasa_actual = 0.0

        # Colores del tema
        self.COLOR_FONDO = "#0d0d0d"
        self.COLOR_PANEL = "#1a1010"
        self.COLOR_NARANJA = "#ff6600"
        self.COLOR_ROJO = "#ff2200"
        self.COLOR_ROJO_BRILLANTE = "#ff0000"
        self.COLOR_AMARILLO = "#ffaa00"
        self.COLOR_VERDE = "#00ff88"
        self.COLOR_TEXTO = "#e0d0c0"
        self.COLOR_TEXTO_BRILLANTE = "#ffffff"

        self._configurar_ventana()
        self._construir_interfaz()
        self._iniciar_animaciones_globales()

    # ---------------------------------------------------------------------
    # CONFIGURACIÓN DE VENTANA
    # ---------------------------------------------------------------------

    def _configurar_ventana(self):
        self.root.protocol("WM_DELETE_WINDOW", self._cerrar_sistema)

    def _cerrar_sistema(self):
        if messagebox.askyesno(
            "TERMINACIÓN DE SESIÓN",
            "¿Confirmar desconexión del sistema de sincronización?",
            icon="warning"
        ):
            for anim_id in self.animaciones_activas[:]:
                self.root.after_cancel(anim_id)
            self.root.destroy()

    # ---------------------------------------------------------------------
    # CONSTRUCTOR DE INTERFAZ
    # ---------------------------------------------------------------------

    def _construir_interfaz(self):
        # --- Marco principal con borde animado ---
        self.frame_principal = tk.Frame(
            self.root, bg=self.COLOR_PANEL,
            highlightbackground=self.COLOR_NARANJA,
            highlightthickness=2
        )
        self.frame_principal.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self._construir_encabezado()
        self._construir_panel_biometria()
        self._construir_panel_resultados()
        self._construir_panel_alerta()
        self._construir_barra_inferior()

    # ---------------------------------------------------------------------
    # ENCABEZADO
    # ---------------------------------------------------------------------

    def _construir_encabezado(self):
        header_frame = tk.Frame(self.frame_principal, bg=self.COLOR_PANEL)
        header_frame.pack(fill=tk.X, pady=(5, 10))

        # Línea decorativa superior
        linea = tk.Frame(header_frame, bg=self.COLOR_NARANJA, height=3)
        linea.pack(fill=tk.X, pady=(0, 8))

        tk.Label(
            header_frame,
            text="⚡ SIMULADOR DE SINCRONIZACIÓN NEURONAL ⚡",
            font=("Courier New", 18, "bold"),
            fg=self.COLOR_NARANJA,
            bg=self.COLOR_PANEL
        ).pack()

        tk.Label(
            header_frame,
            text="AGENCIA CIENTÍFICA CLASIFICADA — DIVISIÓN NEURO-INTEGRACIÓN",
            font=("Courier New", 9),
            fg="#664433",
            bg=self.COLOR_PANEL
        ).pack(pady=(2, 0))

        self.lbl_reloj = tk.Label(
            header_frame,
            text="",
            font=("Courier New", 9),
            fg="#444444",
            bg=self.COLOR_PANEL
        )
        self.lbl_reloj.pack(pady=(4, 0))

    # ---------------------------------------------------------------------
    # Ingreso de biometría
    # ---------------------------------------------------------------------

    def _construir_panel_biometria(self):
        panel = tk.LabelFrame(
            self.frame_principal,
            text=" ▸ INGRESO DE BIOMETRÍA NEURAL",
            font=("Courier New", 11, "bold"),
            fg=self.COLOR_NARANJA,
            bg=self.COLOR_PANEL,
            highlightbackground=self.COLOR_NARANJA,
            highlightthickness=1,
            padx=15,
            pady=12
        )
        panel.pack(fill=tk.X, padx=15, pady=(5, 8))

        # --- Campo: Frecuencia de Pulsos ---
        frame_pulsos = tk.Frame(panel, bg=self.COLOR_PANEL)
        frame_pulsos.pack(fill=tk.X, pady=(0, 10))

        tk.Label(
            frame_pulsos,
            text="⚡ Frecuencia de Pulsos (Hz):",
            font=("Courier New", 10, "bold"),
            fg=self.COLOR_AMARILLO,
            bg=self.COLOR_PANEL
        ).pack(anchor="w")

        self.var_pulsos = tk.StringVar(value="")
        self.entry_pulsos = tk.Entry(
            frame_pulsos,
            textvariable=self.var_pulsos,
            font=("Courier New", 14),
            bg="#0a0505",
            fg=self.COLOR_VERDE,
            insertbackground=self.COLOR_VERDE,
            highlightbackground="#333333",
            highlightthickness=2,
            relief="flat"
        )
        self.entry_pulsos.pack(fill=tk.X, pady=(4, 0), ipady=6)
        self.entry_pulsos.focus()

        # --- Campo: Profundidad de Conexión ---
        frame_profundidad = tk.Frame(panel, bg=self.COLOR_PANEL)
        frame_profundidad.pack(fill=tk.X, pady=(0, 5))

        tk.Label(
            frame_profundidad,
            text="◈ Profundidad de Conexión (Nivel):",
            font=("Courier New", 10, "bold"),
            fg=self.COLOR_AMARILLO,
            bg=self.COLOR_PANEL
        ).pack(anchor="w")

        self.var_profundidad = tk.StringVar(value="")
        self.entry_profundidad = tk.Entry(
            frame_profundidad,
            textvariable=self.var_profundidad,
            font=("Courier New", 14),
            bg="#0a0505",
            fg=self.COLOR_VERDE,
            insertbackground=self.COLOR_VERDE,
            highlightbackground="#333333",
            highlightthickness=2,
            relief="flat"
        )
        self.entry_profundidad.pack(fill=tk.X, pady=(4, 0), ipady=6)

        # --- Botones ---
        frame_botones = tk.Frame(panel, bg=self.COLOR_PANEL)
        frame_botones.pack(fill=tk.X, pady=(10, 0))

        self.btn_sincronizar = tk.Button(
            frame_botones,
            text="⚡ INICIAR SINCRONIZACIÓN ⚡",
            font=("Courier New", 12, "bold"),
            fg=self.COLOR_TEXTO_BRILLANTE,
            bg="#aa2200",
            activebackground="#ff4400",
            activeforeground="#ffffff",
            relief="flat",
            padx=20,
            pady=8,
            cursor="hand2",
            command=self._ejecutar_sincronizacion
        )
        self.btn_sincronizar.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))

        self.btn_limpiar = tk.Button(
            frame_botones,
            text="⟲ REINICIAR SISTEMA",
            font=("Courier New", 10, "bold"),
            fg=self.COLOR_TEXTO,
            bg="#2a2a2a",
            activebackground="#444444",
            activeforeground="#ffffff",
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2",
            command=self._reiniciar_sistema
        )
        self.btn_limpiar.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(5, 0))

        # Binding Enter
        self.entry_pulsos.bind("<Return>", lambda e: self._ejecutar_sincronizacion())
        self.entry_profundidad.bind("<Return>", lambda e: self._ejecutar_sincronizacion())

    # ---------------------------------------------------------------------
    # PANEL DE RESULTADOS
    # ---------------------------------------------------------------------

    def _construir_panel_resultados(self):
        panel = tk.LabelFrame(
            self.frame_principal,
            text=" ▸ RESULTADO DE SINCRONIZACIÓN",
            font=("Courier New", 11, "bold"),
            fg=self.COLOR_NARANJA,
            bg=self.COLOR_PANEL,
            highlightbackground="#332222",
            highlightthickness=1,
            padx=15,
            pady=12
        )
        panel.pack(fill=tk.X, padx=15, pady=(0, 8))

        # Canvas para la barra de sincronización animada
        self.canvas_sync = tk.Canvas(
            panel,
            height=40,
            bg="#0a0505",
            highlightthickness=0,
            bd=0
        )
        self.canvas_sync.pack(fill=tk.X, pady=(0, 5))

        # Barra de fondo
        self.barra_fondo = self.canvas_sync.create_rectangle(
            0, 0, 800, 40,
            fill="#1a1010",
            outline="#333333",
            width=1
        )
        # Barra de progreso
        self.barra_progreso = self.canvas_sync.create_rectangle(
            0, 0, 0, 40,
            fill=self.COLOR_NARANJA,
            outline=""
        )
        # Texto de porcentaje sobre la barra
        self.txt_barra = self.canvas_sync.create_text(
            400, 20,
            text="— ESPERANDO DATOS —",
            font=("Courier New", 14, "bold"),
            fill="#555555"
        )

        # Label de resultado detallado
        self.lbl_resultado = tk.Label(
            panel,
            text="Ingrese los parámetros neurales del piloto para calcular la tasa de sincronización.",
            font=("Courier New", 10),
            fg="#555555",
            bg=self.COLOR_PANEL,
            justify="left",
            wraplength=750
        )
        self.lbl_resultado.pack(fill=tk.X, pady=(5, 0))

        # Canvas para el medidor circular animado
        self.canvas_medidor = tk.Canvas(
            panel,
            width=120,
            height=120,
            bg=self.COLOR_PANEL,
            highlightthickness=0
        )
        self.canvas_medidor.pack(pady=(8, 0))

        # Arco del medidor (fondo)
        self.medidor_fondo = self.canvas_medidor.create_arc(
            10, 10, 110, 110,
            start=135,
            extent=270,
            fill="",
            outline="#333333",
            width=8,
            style="arc"
        )
        # Arco del medidor (valor)
        self.medidor_arco = self.canvas_medidor.create_arc(
            10, 10, 110, 110,
            start=135,
            extent=0,
            fill="",
            outline=self.COLOR_NARANJA,
            width=8,
            style="arc"
        )
        # Texto del medidor
        self.medidor_texto = self.canvas_medidor.create_text(
            60, 60,
            text="0%",
            font=("Courier New", 16, "bold"),
            fill="#555555"
        )

    # ---------------------------------------------------------------------
    # PANEL DE ALERTA
    # ---------------------------------------------------------------------

    def _construir_panel_alerta(self):
        panel = tk.LabelFrame(
            self.frame_principal,
            text=" ▸ ESTADO DE ALERTA OPERATIVA",
            font=("Courier New", 11, "bold"),
            fg=self.COLOR_NARANJA,
            bg=self.COLOR_PANEL,
            highlightbackground="#332222",
            highlightthickness=1,
            padx=15,
            pady=10
        )
        panel.pack(fill=tk.X, padx=15, pady=(0, 5))

        # Indicador de estado (círculo)
        self.canvas_alerta = tk.Canvas(
            panel,
            width=50,
            height=50,
            bg=self.COLOR_PANEL,
            highlightthickness=0
        )
        self.canvas_alerta.pack(side=tk.LEFT, padx=(0, 15))

        self.indicador_alerta = self.canvas_alerta.create_oval(
            10, 10, 40, 40,
            fill="#333333",
            outline="#555555",
            width=2
        )

        # Texto de alerta
        self.lbl_alerta = tk.Label(
            panel,
            text="SISTEMA EN ESPERA",
            font=("Courier New", 13, "bold"),
            fg="#555555",
            bg=self.COLOR_PANEL
        )
        self.lbl_alerta.pack(side=tk.LEFT, fill=tk.X, expand=True, pady=5)

        # Canvas para animación de ondas de alerta
        self.canvas_ondas = tk.Canvas(
            panel,
            width=200,
            height=50,
            bg=self.COLOR_PANEL,
            highlightthickness=0
        )
        self.canvas_ondas.pack(side=tk.RIGHT, padx=(10, 0))

        self.ondas_data = []
        for i in range(20):
            x = i * 10
            self.ondas_data.append(
                self.canvas_ondas.create_line(x, 25, x + 10, 25, fill="#222222", width=2)
            )

    # ---------------------------------------------------------------------
    # BARRA INFERIOR
    # ---------------------------------------------------------------------

    def _construir_barra_inferior(self):
        frame = tk.Frame(self.frame_principal, bg=self.COLOR_PANEL)
        frame.pack(fill=tk.X, padx=15, pady=(0, 5))

        tk.Frame(frame, bg=self.COLOR_NARANJA, height=2).pack(fill=tk.X)

        self.lbl_estado = tk.Label(
            frame,
            text="Sistema de Sincronización Neural — Protocolo Activo — Versión 3.7.1",
            font=("Courier New", 8),
            fg="#444444",
            bg=self.COLOR_PANEL
        )
        self.lbl_estado.pack(pady=(5, 3))

    # =====================================================================
    # LÓGICA DE SINCRONIZACIÓN
    # =====================================================================

    def _ejecutar_sincronizacion(self):
        try:
            pulsos = float(self.var_pulsos.get().strip())
            profundidad = float(self.var_profundidad.get().strip())
        except ValueError:
            self._mostrar_error("ENTRADA INVÁLIDA", "Los valores deben ser numéricos. Verifique los campos de biometría.")
            return

        if pulsos <= 0 or profundidad <= 0:
            self._mostrar_error("PARÁMETRO INVÁLIDO", "Los valores deben ser mayores a cero. La frecuencia y profundidad no pueden ser nulas.")
            return

        if pulsos > 500:
            self._mostrar_error("FRECUENCIA EXCEDIDA", "La frecuencia de pulsos excede el límite seguro (500 Hz). Reduzca el valor para evitar daño neural irreversible.")
            return

        if profundidad > 100:
            self._mostrar_error("PROFUNDIDAD EXCEDIDA", "La profundidad de conexión excede el rango operativo (100). Reduzca el valor inmediatamente.")
            return

        # Calcular tasa
        self.tasa_actual = NeuralSyncEngine.calcular_tasa(pulsos, profundidad)
        informe = NeuralSyncEngine.evaluar_riesgo(self.tasa_actual)

        # Actualizar interfaz
        self.calc_realizado = True
        self._actualizar_resultados(informe)
        self._actualizar_alerta(informe)
        self._animar_barra(informe["tasa"], informe["color"])
        self._animar_medidor(informe["tasa"], informe["color"])

        if informe["alerta"]:
            self._activar_alerta_visual(informe)

    def _actualizar_resultados(self, informe: dict):
        nivel = informe["nivel"]
        tasa = informe["tasa"]

        self.lbl_resultado.config(
            text=f"NIVEL: {nivel} | TASA: {tasa}%\n{informe['mensaje']}",
            fg=informe["color"],
            font=("Courier New", 11, "bold" if informe["alerta"] else "normal")
        )

    def _actualizar_alerta(self, informe: dict):
        color = informe["color"]
        nivel = informe["nivel"]
        icono = informe["icono"]

        self.lbl_alerta.config(
            text=f"{icono} ESTADO: {nivel}",
            fg=color,
            font=("Courier New", 13, "bold")
        )

        self.canvas_alerta.itemconfig(
            self.indicador_alerta,
            fill=color,
            outline=color
        )

    # =====================================================================
    # ANIMACIONES
    # =====================================================================

    def _animar_barra(self, tasa_objetivo: float, color: str):
        """Anima la barra de sincronización progresivamente."""
        pasos = 60
        valor_actual = 0.0
        incremento = tasa_objetivo / pasos
        max_ancho = 790  # ancho máximo de la barra

        def _paso():
            nonlocal valor_actual
            valor_actual += incremento
            if valor_actual >= tasa_objetivo:
                valor_actual = tasa_objetivo

            ancho = min((valor_actual / 200) * max_ancho, max_ancho)
            self.canvas_sync.coords(
                self.barra_progreso, 0, 0, ancho, 40
            )
            self.canvas_sync.itemconfig(
                self.barra_progreso,
                fill=color
            )
            self.canvas_sync.itemconfig(
                self.txt_barra,
                text=f"{valor_actual:.1f}% SINCRONIZACIÓN",
                fill=color
            )

            if valor_actual < tasa_objetivo:
                anim_id = self.root.after(15, _paso)
                self.animaciones_activas.append(anim_id)

        _paso()

    def _animar_medidor(self, tasa_objetivo: float, color: str):
        """Anima el medidor circular de sincronización."""
        pasos = 50
        valor_actual = 0.0
        incremento = tasa_objetivo / pasos
        max_extent = 270  # grados totales del arco

        def _paso():
            nonlocal valor_actual
            valor_actual += incremento
            if valor_actual >= tasa_objetivo:
                valor_actual = tasa_objetivo

            extent = (valor_actual / 200) * max_extent
            extent = min(extent, max_extent)

            self.canvas_medidor.itemconfig(
                self.medidor_arco,
                extent=extent,
                outline=color
            )
            self.canvas_medidor.itemconfig(
                self.medidor_texto,
                text=f"{valor_actual:.0f}%",
                fill=color
            )

            if valor_actual < tasa_objetivo:
                anim_id = self.root.after(20, _paso)
                self.animaciones_activas.append(anim_id)

        _paso()

    def _activar_alerta_visual(self, informe: dict):
        """Activa parpadeo de alerta y ondas si hay riesgo."""
        color = informe["color"]
        parpadeo_activo = [True]

        def _parpadear():
            if not parpadeo_activo[0]:
                return
            self.canvas_alerta.itemconfig(
                self.indicador_alerta,
                fill=color if self.pulso_activo else "#333333",
                outline=color if self.pulso_activo else "#555555"
            )
            self.pulso_activo = not self.pulso_activo
            anim_id = self.root.after(400, _parpadear)
            self.animaciones_activas.append(anim_id)

        _parpadear()
        self._animar_ondas_alerta(color)

        # Guardar referencia para poder detener
        self._alerta_ref = parpadeo_activo

    def _animar_ondas_alerta(self, color: str):
        """Anima ondas de alerta en el canvas lateral."""
        fase = [0.0]

        def _actualizar_ondas():
            fase[0] += 0.15
            for i, linea_id in enumerate(self.ondas_data):
                x = i * 10
                y = 25 + math.sin(fase[0] + i * 0.5) * 15
                intensidad = max(0.2, abs(math.sin(fase[0] + i * 0.5)))
                r = int(color[1:3], 16)
                g = int(color[3:5], 16)
                b = int(color[5:7], 16)
                r = int(r * intensidad)
                g = int(g * intensidad)
                b = int(b * intensidad)
                color_actual = f"#{r:02x}{g:02x}{b:02x}"
                self.canvas_ondas.coords(
                    linea_id,
                    x, 25, x + 10, y
                )
                self.canvas_ondas.itemconfig(linea_id, fill=color_actual, width=2)

            anim_id = self.root.after(30, _actualizar_ondas)
            self.animaciones_activas.append(anim_id)

        _actualizar_ondas()

    def _iniciar_animaciones_globales(self):
        """Inicia animaciones de fondo que corren continuamente."""
        self._animar_reloj()
        self._animar_borde_pulsante()
        self._animar_particulas_fondo()

    def _animar_reloj(self):
        def _actualizar():
            ahora = datetime.now()
            self.lbl_reloj.config(
                text=f"TIMESTAMP: {ahora.strftime('%Y-%m-%d %H:%M:%S')} | OPERADOR: [CLASIFICADO]"
            )
            anim_id = self.root.after(1000, _actualizar)
            self.animaciones_activas.append(anim_id)
        _actualizar()

    def _animar_borde_pulsante(self):
        """El borde del panel principal pulsa suavemente."""
        intensidad = 0.0
        direccion = 1

        def _pulsar():
            nonlocal intensidad, direccion
            intensidad += 0.02 * direccion
            if intensidad >= 1.0:
                direccion = -1
            elif intensidad <= 0.0:
                direccion = 1

            r = int(255 * (0.3 + 0.7 * intensidad))
            g = int(102 * intensidad)
            b = 0
            color = f"#{r:02x}{g:02x}{b:02x}"

            self.frame_principal.config(highlightbackground=color)
            anim_id = self.root.after(30, _pulsar)
            self.animaciones_activas.append(anim_id)

        _pulsar()

    def _animar_particulas_fondo(self):
        """Crea partículas flotantes en un canvas de fondo."""
        canvas_particulas = tk.Canvas(
            self.frame_principal,
            bg=self.COLOR_PANEL,
            highlightthickness=0,
            height=0
        )

        particulas = []
        for _ in range(15):
            x = random.randint(10, 790)
            y = random.randint(10, 600)
            radio = random.uniform(1, 3)
            vx = random.uniform(-0.5, 0.5)
            vy = random.uniform(-0.5, 0.5)
            color_val = random.choice([self.COLOR_NARANJA, self.COLOR_ROJO, self.COLOR_AMARILLO])
            oval_id = canvas_particulas.create_oval(
                x, y, x + radio * 2, y + radio * 2,
                fill=color_val,
                outline=""
            )
            particulas.append({
                "id": oval_id,
                "x": x, "y": y,
                "vx": vx, "vy": vy,
                "radio": radio,
                "color": color_val,
                "alfa": random.uniform(0.1, 0.6)
            })

        def _mover_particulas():
            for p in particulas:
                p["x"] += p["vx"]
                p["y"] += p["vy"]

                if p["x"] < 0 or p["x"] > 790:
                    p["vx"] *= -1
                if p["y"] < 0 or p["y"] > 600:
                    p["vy"] *= -1

                alpha = p["alfa"] * (0.5 + 0.5 * math.sin(
                    datetime.now().timestamp() * 2 + particulas.index(p)
                ))
                r = int(p["color"][1:3], 16)
                g = int(p["color"][3:5], 16)
                b = int(p["color"][5:7], 16)
                r = int(r * alpha * 2)
                g = int(g * alpha * 2)
                b = int(b * alpha * 2)
                color_actual = f"#{r:02x}{g:02x}{b:02x}"

                canvas_particulas.coords(
                    p["id"],
                    p["x"], p["y"],
                    p["x"] + p["radio"] * 2, p["y"] + p["radio"] * 2
                )
                canvas_particulas.itemconfig(p["id"], fill=color_actual)

            anim_id = self.root.after(33, _mover_particulas)
            self.animaciones_activas.append(anim_id)

        _mover_particulas()

    # ---------------------------------------------------------------------
    # UTILIDADES
    # ---------------------------------------------------------------------

    def _reiniciar_sistema(self):
        """Reinicia todos los valores y animaciones de alerta."""
        self.var_pulsos.set("")
        self.var_profundidad.set("")
        self.calc_realizado = False
        self.tasa_actual = 0.0
        self.pulso_activo = False

        # Detener parpadeo de alerta
        if hasattr(self, "_alerta_ref"):
            self._alerta_ref[0] = False

        # Resetear barra
        self.canvas_sync.coords(self.barra_progreso, 0, 0, 0, 40)
        self.canvas_sync.itemconfig(self.barra_progreso, fill=self.COLOR_NARANJA)
        self.canvas_sync.itemconfig(self.txt_barra, text="— ESPERANDO DATOS —", fill="#555555")

        # Resetear medidor
        self.canvas_medidor.itemconfig(self.medidor_arco, extent=0, outline=self.COLOR_NARANJA)
        self.canvas_medidor.itemconfig(self.medidor_texto, text="0%", fill="#555555")

        # Resetear alerta
        self.lbl_alerta.config(text="SISTEMA EN ESPERA", fg="#555555", font=("Courier New", 13, "bold"))
        self.canvas_alerta.itemconfig(self.indicador_alerta, fill="#333333", outline="#555555")

        # Resetear ondas
        for linea_id in self.ondas_data:
            x = self.ondas_data.index(linea_id) * 10
            self.canvas_ondas.coords(linea_id, x, 25, x + 10, 25)
            self.canvas_ondas.itemconfig(linea_id, fill="#222222", width=2)

        # Resetear resultado
        self.lbl_resultado.config(
            text="Ingrese los parámetros neurales del piloto para calcular la tasa de sincronización.",
            fg="#555555",
            font=("Courier New", 10)
        )

        self.entry_pulsos.focus()

    def _mostrar_error(self, titulo: str, mensaje: str):
        messagebox.showwarning(
            titulo,
            mensaje,
            parent=self.root
        )


# =============================================================================
# PUNTO DE ENTRIDA — EJECUCIÓN DEL SIMULADOR
# =============================================================================

def main():
    """
    Inicializa y ejecuta el Simulador de Sincronización Neuronal.
    Protocolo de inicio: verificación de integridad del sistema.
    """
    root = tk.Tk()

    # Forzar tema oscuro a nivel de sistema (si disponible)
    try:
        root.tk.call("source", "/dev/null")  # placeholder para ttkthemes
    except Exception:
        pass

    app = NeuralSyncPanel(root)
    root.mainloop()


if __name__ == "__main__":
    # =====================================================================
    # INICIALIZACIÓN DEL SISTEMA DE SINCRONIZACIÓN NEURONAL
    # =====================================================================
    # >> Cargando módulos de cálculo no lineal... OK
    # >> Inicializando interfaz de panel central... OK
    # >> Verificando protocolos de seguridad... OK
    # >> Sistema listo. Esperando ingreso de biometría...
    # =====================================================================
    print("=" * 65)
    print(" NEURAL SYNC SIMULATOR v3.7.1")
    print(" AGENCIA CIENTÍFICA CLASIFICADA — ACCESO OMEGA-VERMELHO")
    print("=" * 65)
    main()
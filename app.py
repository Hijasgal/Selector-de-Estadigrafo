# =============================================================================
# GUÍA RÁPIDA DE SELECCIÓN DE PRUEBAS ESTADÍSTICAS PARA INVESTIGACIÓN EN SALUD
# Aplicación Web Interactiva - Versión 1.2
# Autor: Dr. Jorge Fernández
# =============================================================================

import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="Selector de Pruebas Estadísticas",
    page_icon="📊",
    layout="centered"
)

# =============================================================================
# ESTILOS CSS PERSONALIZADOS
# =============================================================================
st.markdown("""
    <style>
    .main {background-color: #f5f5f5;}
    .stButton>button {
        background-color: #1565c0;
        color: white;
        font-weight: bold;
    }
    .result-box {
        background-color: #e3f2fd;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #1565c0;
        margin: 20px 0;
    }
    .warning-box {
        background-color: #fff3e0;
        padding: 15px;
        border-radius: 5px;
        border-left: 5px solid #ef6c00;
    }
    .supervivencia-box {
        background-color: #ffebee;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #c62828;
    }
    .footer {
        margin-top: 50px;
        padding-top: 20px;
        border-top: 1px solid #ddd;
        text-align: center;
        font-size: 12px;
        color: #666;
    }
    </style>
    """, unsafe_allow_html=True)

# =============================================================================
# ENCABEZADO
# =============================================================================
st.title("📊 Selector de Pruebas Estadísticas")
st.subheader("Para Investigación en Ciencias de la Salud")
st.markdown("---")

st.markdown("""
**Instrucciones:** Responda las preguntas en orden. El sistema le recomendará 
la prueba estadística adecuada según su diseño de investigación.
""")

# =============================================================================
# FORMULARIO PRINCIPAL
# =============================================================================

st.header("1. Identificación de la Variable Dependiente")

var_type = st.radio(
    "¿Cuál es el tipo de Variable Dependiente (resultado)?",
    options=[
        "Cuantitativa Continua (ej: peso, presión arterial, edad)",
        "Cualitativa Categórica (ej: sexo, presencia de enfermedad, tipo de parto)",
        "Ordinal / Escala (ej: Likert, estadio clínico, dolor leve/moderado/grave)",
        "Tiempo hasta Evento (ej: supervivencia, tiempo hasta recidiva)"
    ],
    index=None
)

# =============================================================================
# LÓGICA DE DECISIÓN - RAMA 1: CUANTITATIVA
# =============================================================================
if var_type == "Cuantitativa Continua (ej: peso, presión arterial, edad)":
    
    st.header("2. Objetivo del Análisis")
    objetivo = st.radio(
        "¿Qué desea realizar?",
        options=[
            "Comparar grupos (ej: tratamiento A vs tratamiento B)",
            "Predecir o ajustar por factores de confusión (Multivariado)"
        ],
        index=None,
        key="quant_obj"
    )
    
    if objetivo == "Predecir o ajustar por factores de confusión (Multivariado)":
        st.markdown("""
        <div class="result-box">
        <h3>📌 Recomendación: Regresión Lineal Múltiple</h3>
        <p><strong>Uso:</strong> Cuando se requiere evaluar el efecto de múltiples variables 
        independientes sobre una variable dependiente cuantitativa, controlando factores de confusión.</p>
        <p><strong>Supuestos clave:</strong></p>
        <ul>
            <li>Linealidad entre VI y VD</li>
            <li>Homocedasticidad (varianza constante de residuos)</li>
            <li>Normalidad de los residuos</li>
            <li>No multicolinealidad (VIF < 10)</li>
        </ul>
        <p><strong>Medida de asociación:</strong> Coeficiente β (cambio en VD por unidad de VI)</p>
        </div>
        """, unsafe_allow_html=True)
    
    elif objetivo == "Comparar grupos (ej: tratamiento A vs tratamiento B)":
        
        st.header("3. Número de Grupos")
        n_grupos = st.radio(
            "¿Cuántos grupos va a comparar?",
            options=["2 grupos", "+2 grupos (3 o más)"],
            index=None,
            key="quant_groups"
        )
        
        if n_grupos:
            
            st.header("4. Relación entre Muestras")
            relacion = st.radio(
                "¿Los grupos son independientes o pareados?",
                options=[
                    "Independientes (sujetos diferentes en cada grupo)",
                    "Pareados (mismos sujetos en diferentes tiempos/condiciones)"
                ],
                index=None,
                key="quant_relacion"
            )
            
            if relacion:
                
                st.header("5. Validación de Supuestos")
                normalidad = st.radio(
                    "¿Los datos cumplen distribución normal? (Shapiro-Wilk p > 0.05)",
                    options=["Sí", "No"],
                    index=None,
                    key="quant_normal"
                )
                
                if normalidad and n_grupos == "+2 grupos (3 o más)" and relacion == "Independientes (sujetos diferentes en cada grupo)":
                    homogeneidad = st.radio(
                        "¿Hay homogeneidad de varianzas? (Levene p > 0.05)",
                        options=["Sí", "No"],
                        index=None,
                        key="quant_homo"
                    )
                else:
                    homogeneidad = "Sí"
                
                if normalidad and homogeneidad:
                    if n_grupos == "2 grupos" and relacion == "Independientes (sujetos diferentes en cada grupo)":
                        prueba = "t-Student para muestras independientes"
                    elif n_grupos == "2 grupos" and relacion == "Pareados (mismos sujetos en diferentes tiempos/condiciones)":
                        prueba = "t-Student para muestras pareadas"
                    elif n_grupos == "+2 grupos (3 o más)" and relacion == "Independientes (sujetos diferentes en cada grupo)":
                        prueba = "ANOVA de un factor (One-Way)"
                    elif n_grupos == "+2 grupos (3 o más)" and relacion == "Pareados (mismos sujetos en diferentes tiempos/condiciones)":
                        prueba = "ANOVA de medidas repetidas"
                    
                    st.markdown(f"""
                    <div class="result-box">
                    <h3>✅ Recomendación: {prueba}</h3>
                    <p><strong>Categoría:</strong> Prueba Paramétrica</p>
                    <p><strong>Reporte:</strong> Incluir media, desviación estándar, t, gl y p-valor.</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                else:
                    if n_grupos == "2 grupos" and relacion == "Independientes (sujetos diferentes en cada grupo)":
                        prueba = "U de Mann-Whitney"
                    elif n_grupos == "2 grupos" and relacion == "Pareados (mismos sujetos en diferentes tiempos/condiciones)":
                        prueba = "Wilcoxon para muestras pareadas"
                    elif n_grupos == "+2 grupos (3 o más)" and relacion == "Independientes (sujetos diferentes en cada grupo)":
                        prueba = "Kruskal-Wallis"
                    elif n_grupos == "+2 grupos (3 o más)" and relacion == "Pareados (mismos sujetos en diferentes tiempos/condiciones)":
                        prueba = "Friedman"
                    
                    st.markdown(f"""
                    <div class="warning-box">
                    <h3>⚠️ Recomendación: {prueba}</h3>
                    <p><strong>Categoría:</strong> Prueba No Paramétrica</p>
                    <p><strong>Reporte:</strong> Incluir mediana, rango intercuartílico, estadístico y p-valor.</p>
                    </div>
                    """, unsafe_allow_html=True)

# =============================================================================
# LÓGICA DE DECISIÓN - RAMA 2: CUALITATIVA
# =============================================================================
elif var_type == "Cualitativa Categórica (ej: sexo, presencia de enfermedad, tipo de parto)":
    
    st.header("2. Objetivo del Análisis")
    objetivo_qual = st.radio(
        "¿Qué desea realizar?",
        options=[
            "Asociación entre variables (Tablas de contingencia)",
            "Predicción con ajuste por confusores (Multivariado)",
            "Medidas pareadas (mismo sujeto, 2 tiempos)"
        ],
        index=None,
        key="qual_obj"
    )
    
    if objetivo_qual == "Predicción con ajuste por confusores (Multivariado)":
        st.markdown("""
        <div class="result-box">
        <h3>📌 Recomendación: Regresión Logística Binaria</h3>
        <p><strong>Uso:</strong> Variable dependiente dicotómica (Sí/No) con ajuste por múltiples variables.</p>
        <p><strong>Supuestos clave:</strong> Linealidad del logit, ausencia de multicolinealidad, mínimo 10 eventos por variable.</p>
        <p><strong>Medida de asociación:</strong> Odds Ratio (OR) con IC 95%</p>
        </div>
        """, unsafe_allow_html=True)
    
    elif objetivo_qual == "Medidas pareadas (mismo sujeto, 2 tiempos)":
        st.markdown("""
        <div class="warning-box">
        <h3>⚠️ Recomendación: Prueba de McNemar</h3>
        <p><strong>Uso:</strong> Comparar proporciones en el mismo grupo en dos momentos diferentes.</p>
        <p><strong>Reporte:</strong> Chi-cuadrado de McNemar, gl=1, p-valor.</p>
        </div>
        """, unsafe_allow_html=True)
    
    elif objetivo_qual == "Asociación entre variables (Tablas de contingencia)":
        
        st.header("3. Tamaño Muestral y Frecuencias Esperadas")
        tamano = st.radio(
            "¿Cuál es el tamaño muestral y frecuencias esperadas?",
            options=[
                "n ≥ 40 y todas las frecuencias esperadas ≥ 5",
                "n < 40 o alguna frecuencia esperada < 5"
            ],
            index=None,
            key="qual_tamano"
        )
        
        if tamano:
            if tamano == "n ≥ 40 y todas las frecuencias esperadas ≥ 5":
                st.markdown("""
                <div class="result-box">
                <h3>✅ Recomendación: Chi-Cuadrado (χ²) de Pearson</h3>
                <p><strong>Reporte:</strong> χ², grados de libertad, p-valor. OR o RR con IC 95%.</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="warning-box">
                <h3>⚠️ Recomendación: Prueba Exacta de Fisher</h3>
                <p><strong>Uso:</strong> Muestras pequeñas o frecuencias esperadas bajas.</p>
                <p><strong>Reporte:</strong> p-valor exacto de Fisher.</p>
                </div>
                """, unsafe_allow_html=True)

# =============================================================================
# LÓGICA DE DECISIÓN - RAMA 3: ORDINAL
# =============================================================================
elif var_type == "Ordinal / Escala (ej: Likert, estadio clínico, dolor leve/moderado/grave)":
    
    st.header("2. Objetivo del Análisis")
    objetivo_ord = st.radio(
        "¿Qué desea realizar?",
        options=["Comparar grupos", "Asociar dos variables ordinales"],
        index=None,
        key="ord_obj"
    )
    
    if objetivo_ord == "Asociar dos variables ordinales":
        st.markdown("""
        <div class="warning-box">
        <h3>⚠️ Recomendación: Correlación de Spearman o Kendall Tau</h3>
        <p><strong>Reporte:</strong> Coeficiente rho/tau, p-valor.</p>
        </div>
        """, unsafe_allow_html=True)
    
    elif objetivo_ord == "Comparar grupos":
        st.header("3. Número de Grupos")
        n_grupos_ord = st.radio(
            "¿Cuántos grupos va a comparar?",
            options=["2 grupos", "+2 grupos (3 o más)"],
            index=None,
            key="ord_groups"
        )
        
        if n_grupos_ord:
            st.header("4. Relación entre Muestras")
            relacion_ord = st.radio(
                "¿Los grupos son independientes o pareados?",
                options=["Independientes", "Pareados"],
                index=None,
                key="ord_relacion"
            )
            
            if relacion_ord:
                if n_grupos_ord == "2 grupos" and relacion_ord == "Independientes":
                    prueba = "U de Mann-Whitney"
                elif n_grupos_ord == "2 grupos" and relacion_ord == "Pareados":
                    prueba = "Wilcoxon para muestras pareadas"
                elif n_grupos_ord == "+2 grupos (3 o más)" and relacion_ord == "Independientes":
                    prueba = "Kruskal-Wallis"
                elif n_grupos_ord == "+2 grupos (3 o más)" and relacion_ord == "Pareados":
                    prueba = "Friedman"
                
                st.markdown(f"""
                <div class="warning-box">
                <h3>⚠️ Recomendación: {prueba}</h3>
                <p><strong>Categoría:</strong> Prueba No Paramétrica</p>
                </div>
                """, unsafe_allow_html=True)

# =============================================================================
# LÓGICA DE DECISIÓN - RAMA 4: SUPERVIVENCIA
# =============================================================================
elif var_type == "Tiempo hasta Evento (ej: supervivencia, tiempo hasta recidiva)":
    
    st.header("2. Objetivo del Análisis")
    objetivo_surv = st.radio(
        "¿Qué desea realizar?",
        options=[
            "Describir la supervivencia (estimar curva)",
            "Comparar curvas de supervivencia entre grupos",
            "Modelar ajustando por múltiples variables (Multivariado)"
        ],
        index=None,
        key="surv_obj"
    )
    
    if objetivo_surv:
        if objetivo_surv == "Describir la supervivencia (estimar curva)":
            st.markdown("""
            <div class="supervivencia-box">
            <h3>🔴 Recomendación: Kaplan-Meier</h3>
            <p><strong>Reporte:</strong> Curva de supervivencia, mediana, IC 95%.</p>
            </div>
            """, unsafe_allow_html=True)
        elif objetivo_surv == "Comparar curvas de supervivencia entre grupos":
            st.markdown("""
            <div class="supervivencia-box">
            <h3>🔴 Recomendación: Log-Rank (Mantel-Cox)</h3>
            <p><strong>Reporte:</strong> Chi-cuadrado de Log-Rank, gl, p-valor.</p>
            </div>
            """, unsafe_allow_html=True)
        elif objetivo_surv == "Modelar ajustando por múltiples variables (Multivariado)":
            st.markdown("""
            <div class="supervivencia-box">
            <h3>🔴 Recomendación: Regresión de Cox</h3>
            <p><strong>Supuesto clave:</strong> Riesgos proporcionales.</p>
            <p><strong>Medida de asociación:</strong> Hazard Ratio (HR) con IC 95%.</p>
            </div>
            """, unsafe_allow_html=True)

# =============================================================================
# PIE DE PÁGINA Y ACERCA DE (Información del autor actualizada)
# =============================================================================
st.markdown("---")

with st.expander("Acerca de esta herramienta"):
    st.markdown("""
    - **Autor:** Dr. Jorge Fernández
    - **Especialidad:** Ginecología y Obstetricia
    - **Formación:** Diplomado en Metodología de la Investigación y Bioestadística
    - **Experiencia:** +30 años tutorando tesis e investigaciones
    - **Versión:** 1.2
    """)

st.markdown("""
<div class="footer">
<p><strong>Referencias:</strong> Hulley SB et al. Designing Clinical Research. 5th ed. 2021 | Altman DG. Practical Statistics for Medical Research. 1991</p>
<p><em>Esta herramienta es una guía de orientación. La validación de supuestos estadísticos es responsabilidad del investigador principal.</em></p>
</div>
""", unsafe_allow_html=True)
import sqlite3
from datetime import date

DB_NAME = "bd_bot_tgram_recruiter.db"

def get_conn():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

sql_schema = """
CREATE TABLE IF NOT EXISTS usuarios (
    id_telegram INTEGER PRIMARY KEY, 
    user_name TEXT NULL, 
    user_fn TEXT NULL, 
    user_date DATETIME NULL,
    user_ult_act DATETIME NULL
);

CREATE TABLE IF NOT EXISTS cvs (
    id_cv INTEGER PRIMARY KEY AUTOINCREMENT,
    id_telegram INTEGER NOT NULL, 
    cv_storage_path TEXT NOT NULL,
    cv_created DATETIME NOT NULL,
    FOREIGN KEY (id_telegram) REFERENCES usuarios(id_telegram)
); 

CREATE TABLE IF NOT EXISTS ofertas (
    id_oferta INTEGER PRIMARY KEY AUTOINCREMENT,
    id_telegram INTEGER NOT NULL,
    text_oferta TEXT NOT NULL,
    text_limpio_oferta TEXT NOT NULL,
    skills_oferta TEXT,
    seniority_oferta TEXT,
    anios_exp_oferta TEXT,
    educacion_oferta TEXT,
    idioma_oferta TEXT,
    soft_sk_oferta TEXT,
    created_analisis DATE NOT NULL,
    FOREIGN KEY (id_telegram) REFERENCES usuarios(id_telegram)
);

CREATE TABLE IF NOT EXISTS analisis (
    id_analisis INTEGER PRIMARY KEY AUTOINCREMENT,
    id_telegram INTEGER NOT NULL,
    id_cv INTEGER NOT NULL, 
    id_oferta INTEGER NOT NULL,
    balanceo_analisis TEXT,
    matcheo_analisis TEXT,
    score_analisis TEXT,
    mensaje_analisis TEXT,
    created_analisis DATETIME NOT NULL,
    FOREIGN KEY (id_telegram) REFERENCES usuarios(id_telegram),
    FOREIGN KEY (id_cv) REFERENCES cvs(id_cv),
    FOREIGN KEY (id_oferta) REFERENCES ofertas(id_oferta)
);
CREATE TABLE IF NOT EXISTS limites_diarios (
    id_telegram INTEGER,
    fecha DATE,
    consultas INTEGER,
    PRIMARY KEY (id_telegram, fecha)
);
"""

#-- crea base de datos
def crea_bd():
    conn = get_conn()
    conn.executescript(sql_schema)
    conn.commit()
    conn.close()

#--registra usuarios
def registrar_usuario(update):
    id_telegram = update.effective_user.id
    username = update.effective_user.username
    nombre = update.effective_user.first_name

    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
        INSERT OR IGNORE INTO usuarios
        (id_telegram, user_name, user_fn, user_date)
        VALUES (?, ?, ?, datetime('now'))
    """, (id_telegram, username, nombre))

    conn.commit()
    conn.close()

#--funciones de consulta, update e ingreso de datos
def envia_pdf(id_telegram, ruta_archivo):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO cvs (id_telegram, cv_storage_path, cv_created)
    VALUES (?,?, datetime('now'))    
    """, (id_telegram, ruta_archivo))
    id_cv = cur.lastrowid 
    conn.commit()
    conn.close()
    return id_cv

def envia_oferta(id_telegram, oferta, texto_limpio_oferta, skills, seniority, exp, educacion, idioma,sk):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO ofertas (id_telegram, text_oferta, text_limpio_oferta, skills_oferta, seniority_oferta, anios_exp_oferta, educacion_oferta, idioma_oferta, soft_sk_oferta, created_analisis)
    VALUES (?,?,?,?,?,?,?,?,?, datetime('now'))    
    """,(id_telegram, oferta, texto_limpio_oferta,skills, seniority, exp,educacion,idioma,sk))
    id_oferta = cur.lastrowid 
    conn.commit()
    conn.close()
    return id_oferta

def carga_analisis ( id_telegram, id_cv, id_oferta, balanceo_analisis, matcheo_analisis, score_analisis, mensaje_analisis):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO analisis (id_telegram, id_cv, id_oferta, balanceo_analisis, matcheo_analisis, score_analisis, mensaje_analisis, created_analisis)
    VALUES (?,?,?,?,?,?,?, datetime('now'))    
    """,( id_telegram, id_cv, id_oferta, balanceo_analisis, matcheo_analisis, score_analisis, mensaje_analisis))
    conn.commit()
    conn.close()

def puede_consultar(id_telegram, limite=5):
    hoy = date.today().isoformat()
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
        SELECT consultas FROM limites_diarios
        WHERE id_telegram=? AND fecha=?
    """, (id_telegram, hoy))

    fila = cur.fetchone()

    if fila is None:
        #--primera consulta del día
        cur.execute("""
            INSERT INTO limites_diarios (id_telegram, fecha, consultas)
            VALUES (?, ?, 1)
        """, (id_telegram, hoy))
        conn.commit()
        conn.close()
        return True

    consultas = fila[0]

    if consultas >= limite:
        conn.close()
        return False

    #--incrementa contador
    cur.execute("""
        UPDATE limites_diarios
        SET consultas = consultas + 1
        WHERE id_telegram=? AND fecha=?
    """, (id_telegram, hoy))

    conn.commit()
    conn.close()
    return True

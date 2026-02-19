from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, ConversationHandler, filters, MessageHandler
from telegram import Update
from logic import *
import os
from dotenv import load_dotenv
from db_manager import *
from datetime import date

#--estados
subio_pdf = 1
subio_oferta = 2
menu = 3

#--inicialización
crea_bd()
load_dotenv()

#--funciones de cierre automatico
TIMEOUT_SEC = 90
async def timeout_job(context: ContextTypes.DEFAULT_TYPE):
   chat_id = context.job.data["chat_id"]
   user_id = context.job.data["user_id"]

#--limpia user_data del usuario
   if user_id in context.application.user_data:
      context.application.user_data[user_id].clear()
      context.application.user_data[user_id]["expired"] = True

   await context.bot.send_message(
      chat_id=chat_id,
      text="⏱ Sesión cerrada por inactividad. Iniciá una nueva con /Iniciar"
   )

def cancel_timeout(contexto, user_id):
   name = f"timeout_{user_id}"
   jobs = contexto.application.job_queue.get_jobs_by_name(name)
   for j in jobs:
      j.schedule_removal()

def start_timeout(contexto, chat_id, user_id):
   cancel_timeout(contexto, user_id)
   contexto.application.job_queue.run_once(
      timeout_job,
      when=TIMEOUT_SEC,
      data={"chat_id": chat_id, "user_id": user_id},
      name=f"timeout_{user_id}",
   )

#-saludo inicial
async def saludo(update:Update, contexto: ContextTypes.DEFAULT_TYPE):
   cancel_timeout(contexto, update.effective_user.id)
   contexto.user_data.clear()
   contexto.user_data["expired"] = False
   registrar_usuario(update)
   start_timeout(contexto, update.effective_chat.id, update.effective_user.id)
   await update.message.reply_text(
   "👋🤖 *¡Hola! Soy ATSbotScanner.*\n\n"
   "Te explico cómo funciona:\n\n"
   "*1️⃣ Enviás tu CV en formato PDF.*\n"
   "📄 Solo PDF. Sí… *solo PDF* 😄\n\n"
   "*2️⃣ Pegás la oferta laboral* a la que querés aplicar.\n"
   "✍️ Solo copiá el texto y envialo como mensaje.\n\n"
   "*3️⃣ Analizo ambos documentos* y calculo el nivel de coincidencia entre tu perfil y la oferta.\n\n"
   "🚀 *Cuando quieras, enviame tu CV.*\n\n"
   "📧 *Errores, sugerencias o consultas:*\n"
   "alvarof.retamoso@gmail.com",
   parse_mode="Markdown"
   )
   return subio_pdf



#--pdf recibido --
async def pdf_recibido(update:Update, contexto: ContextTypes.DEFAULT_TYPE):
   if contexto.user_data.get("expired"):
      cancel_timeout(contexto, update.effective_user.id)
      await update.message.reply_text("⏱ Sesión expirada. Iniciá de nuevo con /Iniciar")
      return ConversationHandler.END
   
   MAX_MB = 2
   MAX_BYTES = MAX_MB*1024*1024
   
   document = update.message.document
   if document.file_size and document.file_size> MAX_BYTES:
      await update.message.reply_text(
            f"🚨 El PDF es demasiado pesado ({document.file_size/1024/1024:.2f} MB).\n\n"
            f"😊 El máximo permitido es {MAX_MB} MB. Probá comprimirlo y reenviarlo."
      )
      return  subio_pdf
   
   file = await document.get_file()
   cv = f"cv_{update.effective_user.id}.pdf"
   ruta = cv
   start_timeout(contexto, update.effective_chat.id, update.effective_user.id)

   id_telegram = update.effective_user.id
   if not puede_consultar(id_telegram):
      await update.message.reply_text(
      "🚫 Alcanzaste el límite de 5 análisis por día.\nVolvé mañana 🙂")
      return ConversationHandler.END 
   
   await file.download_to_drive(cv)
   id_cv = envia_pdf(id_telegram, ruta)
   contexto.user_data["id_cv"] = id_cv
   
   await update.message.reply_text("✅📄 PDF Recibido")
   await update.message.reply_text("🚀➤ Ahora pegá la oferta de trabajo")

   textocv = texto_cv(cv)
   limpio = limpia_cv(textocv)
   detecta_presentes_cv_tf={
      "skills" : len(conteo_skills(limpio)) >0 ,
      "seniority" : len(ident_seniority(limpio))>0,
      "educacion" : len(ident_educacion (limpio))>0,
      "sk" : len(ident_softk(limpio))>0,
      "idioma" : len(ident_idioma(limpio))>0,
      "experiencia" : detectar_experiencia(textocv.lower())
      }
   
   detecta_presentes_cv_={
      "skills" : conteo_skills(limpio),
      "seniority" : ident_seniority(limpio),
      "educacion" : ident_educacion (limpio),
      "sk" : ident_softk(limpio),
      "idioma" : ident_idioma(limpio),
      "experiencia" : detectar_experiencia(textocv.lower())
      }

   contexto.user_data["cv_limpio"] = limpio
   contexto.user_data["resultados_cv_t_or_f"] = detecta_presentes_cv_tf
   contexto.user_data["resultados_cv_"] = detecta_presentes_cv_
   return subio_oferta

async def procesar_analisis_job(context: ContextTypes.DEFAULT_TYPE):
   job = context.job
   chat_id = job.data["chat_id"]
   user_id = job.data["user_id"]
   if not puede_consultar(user_id):
      await context.bot.send_message(
         chat_id=chat_id,
         text="🚫 Alcanzaste el límite de 5 análisis por día.\nVolvé mañana 🙂"
      )
      return
   oferta = context.application.user_data[user_id].get("oferta_buffer", "")
   detecta_presentes_cv_ = context.application.user_data[user_id].get("resultados_cv_", {})
   
   if not oferta:
      return

   await context.bot.send_message(chat_id=chat_id, text="✅ Oferta Recibida")
   
   id_telegram = user_id
   oferta_str = str(oferta)
   cv_limpio = context.application.user_data[user_id].get("cv_limpio")
   oferta_limpia = limpia_cv(oferta)
   oferta_limpia_str = str(oferta_limpia)

   detecta_presentes_oferta_t_f={
   "skills" : len(conteo_skills(oferta_limpia)) >0 ,
   "seniority" : len(ident_seniority(oferta_limpia))>0,
   "educacion" : len(ident_educacion (oferta_limpia))>0,
   "sk" : len(ident_softk(oferta_limpia))>0,
   "idioma" : len(ident_idioma(oferta_limpia))>0,
   "experiencia": detectar_experiencia(oferta.lower())
   }

   detecta_presentes_oferta_={
   "skills" : conteo_skills(oferta_limpia),
   "seniority" : ident_seniority(oferta_limpia),
   "educacion" : ident_educacion (oferta_limpia),
   "sk" : ident_softk(oferta_limpia),
   "idioma" : ident_idioma(oferta_limpia),
   "experiencia": detectar_experiencia(oferta.lower())
   }
   skills_oferta = str(detecta_presentes_oferta_.get("skills"))
   seniority_oferta = str(detecta_presentes_oferta_.get("seniority"))
   educacion_oferta = str(detecta_presentes_oferta_.get("educacion"))
   sk_ofertas = str(detecta_presentes_oferta_.get("sk"))
   idioma = str(detecta_presentes_oferta_.get("idioma"))
   experiencia = str(detecta_presentes_oferta_.get("experiencia"))

#--informacion extraida para enviar como mensaje
#-cv
   skills_cv_limpia = ", ".join(detecta_presentes_cv_.get('skills',[]))
   seniority_cv_limpia = ", ".join(detecta_presentes_cv_.get('seniority',[]))
   educacion_cv_limpia = ", ".join(detecta_presentes_cv_.get('educacion',[]))
   sk_cv_limpia = ", ".join(detecta_presentes_cv_.get('sk',[]))
   idioma_cv_limpio = ", ".join(detecta_presentes_cv_.get('idioma',[]))
   experiencia_cv = str(detecta_presentes_cv_.get("experiencia"))


#-oferta
   skills_oferta_limpia = ", ".join(detecta_presentes_oferta_.get('skills',[]))
   seniority_oferta_limpia = ", ".join(detecta_presentes_oferta_.get('seniority',[]))
   educacion_oferta_limpia = ", ".join(detecta_presentes_oferta_.get('educacion',[]))
   sk_ofertas_limpia = ", ".join(detecta_presentes_oferta_.get('sk',[]))
   idioma_oferta_limpio = ", ".join(detecta_presentes_oferta_.get('idioma',[]))

   balanceo = balanceo_pesos(detecta_presentes_oferta_t_f)
   conteo = conteo_skills(oferta_limpia)

   id_oferta = envia_oferta(id_telegram,oferta_str, oferta_limpia_str,skills_oferta,seniority_oferta,educacion_oferta,sk_ofertas,idioma,experiencia )
   context.application.user_data[user_id]["id_oferta"] = id_oferta

   context.application.user_data[user_id]["resultados_oferta_t_f"] = detecta_presentes_oferta_t_f
   context.application.user_data[user_id]["resultados_oferta_"] = detecta_presentes_oferta_
   context.application.user_data[user_id]["balance_final"] = balanceo
   await context.bot.send_message(chat_id=chat_id, text="Realizando cálculo")
   await context.bot.send_message(chat_id=chat_id, text="..3...")
   await context.bot.send_message(chat_id=chat_id, text="..2...")
   await context.bot.send_message(chat_id=chat_id, text="..1...")

   await context.bot.send_message(chat_id=chat_id, text=(
   f"*Información identifiacada en tu CV*:\n\n  🧠 *Skills*: {skills_cv_limpia}.\n\n 🎯 *seniority*: {seniority_cv_limpia}\n\n 🎓 *Educación*: {educacion_cv_limpia}\n\n 💬 *Soft Skills*: {sk_cv_limpia}\n\n 🌎 *Idioma*: {idioma_cv_limpio} \n\n 💼 *¿Experiencia Detectada?*: {experiencia_cv}"),parse_mode="Markdown")

   await context.bot.send_message(chat_id=chat_id, text=(
   f"*Información identifiacada en la oferta:*\n\n  🧠 *Skills*: {skills_oferta_limpia}.\n\n 🎯 *seniority*: {seniority_oferta_limpia}\n\n 🎓 *Educación*: {educacion_oferta_limpia}\n\n 💬 *Soft Skills*: {sk_ofertas_limpia}\n\n 🌎 *Idioma*: {idioma_oferta_limpio} \n\n 💼 *¿Experiencia Detectada?*: {experiencia}"),parse_mode="Markdown")
   
   detecta_presentes_oferta_ = context.application.user_data[user_id].get("resultados_oferta_")
   detecta_presentes_cv_ = context.application.user_data[user_id].get("resultados_cv_")
   balanceos = context.application.user_data[user_id].get("balance_final")
   match_test = matcheo(detecta_presentes_oferta_, detecta_presentes_cv_)
   calculo_matcheo = calculo_match(match_test, balanceos)
   mensaje_final = score_final(calculo_matcheo)

   id_telegram = user_id
   id_cv = context.application.user_data[user_id].get("id_cv")
   id_oferta = context.application.user_data[user_id].get("id_oferta")

   balanceos_str= str(balanceos)
   match_test_str = str (match_test)
   calculo_matcheo_str = str(calculo_matcheo)
   mensaje_final_str = str(mensaje_final)
   carga_analisis(id_telegram, id_cv, id_oferta, balanceos_str,match_test_str, calculo_matcheo_str, mensaje_final_str)

   await context.bot.send_message(chat_id=chat_id, text=str(mensaje_final))
   await context.bot.send_message(chat_id=chat_id, text=("Listo ✅\n\n¿Qué querés hacer ahora?\n"
   "*1)* Analizar otro CV\n"
   "*2)* Pegar otra oferta (mismo CV)\n"
   "*3)* Salir"),parse_mode="Markdown")
   
   context.application.user_data[user_id]["esperando_menu"] = True

#--oferta recibida
async def oferta_subida(update:Update, contexto: ContextTypes.DEFAULT_TYPE):
   if contexto.user_data.get("expired"):
      cancel_timeout(contexto, update.effective_user.id)
      await update.message.reply_text("⏱ Sesión expirada. Iniciá de nuevo con /Iniciar")
      return ConversationHandler.END

   if contexto.user_data.get("esperando_menu"):
      return await menu_post(update, contexto)

   id_telegram = update.effective_user.id
   chat_id = update.effective_chat.id
   oferta = update.message.text

   if len(oferta)<100:
      await update.message.reply_text("Ingresá una oferta válida")
      return subio_oferta
   
   start_timeout(contexto, chat_id, id_telegram)
   
   name_job = f"calc_oferta_{id_telegram}"
   jobs_anteriores = contexto.job_queue.get_jobs_by_name(name_job)
   for j in jobs_anteriores:
      j.schedule_removal()
   
   buffer = contexto.user_data.get("oferta_buffer", "")
   contexto.user_data["oferta_buffer"] = buffer + "\n" + oferta
   
   contexto.job_queue.run_once(
      procesar_analisis_job, 
      1.5,
      data={"chat_id": chat_id, "user_id": id_telegram},
      name=name_job
   )
   return subio_oferta

#--calculo de score
async def realiza_calculo(update:Update, contexto: ContextTypes.DEFAULT_TYPE):
   pass

#--menu post análisis
async def menu_post(update: Update, contexto: ContextTypes.DEFAULT_TYPE):
   if update.message.from_user.id == contexto.bot.id:
      return 
   if contexto.user_data.get("expired"):
      cancel_timeout(contexto, update.effective_user.id)
      await update.message.reply_text("⏱ Sesión expirada. Iniciá de nuevo con /Iniciar")
      return ConversationHandler.END

   texto = (update.message.text or "").strip().lower()

   if not texto:
      start_timeout(contexto, update.effective_chat.id, update.effective_user.id)
      return menu

   start_timeout(contexto, update.effective_chat.id, update.effective_user.id)

   if texto in ("1", "otro", "otro cv", "analizar cv", "analizar otro cv", "nuevo cv"):
      contexto.user_data.clear()
      await update.message.reply_text("Dale, enviame otro PDF")
      return subio_pdf

   if texto in ("2", "otra oferta", "cambiar oferta", "nueva oferta", "otra", "cambio oferta"):
      contexto.user_data["esperando_menu"] = False
      contexto.user_data["oferta_buffer"] = ""
      await update.message.reply_text("Pega la nueva oferta")
      return subio_oferta

   if texto in ("3", "salir", "cancelar", "cancel", "no", "chau", "exit", "quit"):
      await update.message.reply_text("Listo, cerrando sesión. ¡Nos vemos! 👋")
      cancel_timeout(contexto, update.effective_user.id)
      contexto.user_data.clear()
      return ConversationHandler.END

   await update.message.reply_text(
      "Solo entiendo 1, 2 o 3 por ahora 😅\n\n"
      "¿Qué querés hacer?\n"
      "1) Analizar otro CV\n"
      "2) Pegar otra oferta (mismo CV)\n"
      "3) Salir"
   )
   return menu

#--error--
async def invalid_message(update: Update, contexto: ContextTypes.DEFAULT_TYPE):
   if contexto.user_data.get("expired"):
      cancel_timeout(contexto, update.effective_user.id)
      await update.message.reply_text("⏱ La sesión anterior expiró. Iniciá de nuevo con /Iniciar")
      return ConversationHandler.END
   start_timeout(contexto, update.effective_chat.id, update.effective_user.id)
   await update.message.reply_text("Error, adjunte un PDF")
   return subio_pdf

#--flujo del bot
flujo = ConversationHandler(
   entry_points= 
   [CommandHandler("start", saludo),
   CommandHandler("Iniciar", saludo)],
   states={
      subio_pdf:[
            CommandHandler("Iniciar", saludo),
            MessageHandler(filters.Document.PDF, pdf_recibido),
            MessageHandler(filters.ALL & ~filters.COMMAND, invalid_message),
      ],
      subio_oferta: [
            CommandHandler("Iniciar", saludo),
            MessageHandler(filters.TEXT & ~filters.COMMAND, oferta_subida),
      ],
      menu:[
         CommandHandler("Iniciar", saludo),
         MessageHandler(filters.TEXT & ~filters.COMMAND, menu_post)
      ]
   },
   fallbacks=[],
)

load_dotenv(".env")
TOKEN_TELEGRAM = os.getenv("TELEGRAM_TOKEN")
application = ApplicationBuilder().token(TOKEN_TELEGRAM).build()

application.add_handler(flujo)
application.run_polling(allowed_updates=Update.ALL_TYPES)
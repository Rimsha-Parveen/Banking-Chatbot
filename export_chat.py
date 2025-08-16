from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def export_chat_history(chat_history):
    doc = SimpleDocTemplate("chat_history.pdf")
    styles = getSampleStyleSheet()
    flowables = []

    for role, message in chat_history:
        flowables.append(Paragraph(f"<b>{role}:</b> {message}", styles["Normal"]))
        flowables.append(Spacer(1, 12))

    doc.build(flowables)

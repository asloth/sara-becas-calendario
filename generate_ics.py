#!/usr/bin/env python3
"""Genera el ICS de fechas de becas de maestria para Sara (plan: postular 2027, mudarse 2028).

Uso: python3 generate_ics.py > becas.ics
Luego commit + push a asloth/sara-becas-calendario (GitHub Pages, content-type text/calendar).
"""
from datetime import date, timedelta

events = [
    ("2027-04-30", "Cierre Fulbright Peru (beca de posgrado)",
     "Cierre esperado de la beca de posgrado Fulbright Peru (EE.UU., inicio 2028). En 2026 fue 26 abr. Confirmar cuando salga la convocatoria.",
     "https://www.fulbright.pe/becaposgradofulbright"),
    ("2027-06-07", "Cierre MEXT Japon (Research Student)",
     "Ventana esperada ~30 abr-7 jun 2027 (Embajada del Japon en Lima). Inicio abril u octubre 2028. Confirmar al publicarse.",
     "https://www.pe.emb-japan.go.jp/"),
    ("2027-09-01", "Cierre KAIST primavera 2028",
     "KAIST International Graduate Admission Spring 2028. Ventana esperada ~18 ago-1 sep 2027. Marcar la KAIST Scholarship en la aplicacion.",
     "https://admission.kaist.ac.kr/intl-graduate/"),
    ("2027-09-03", "Cierre DAAD STEM Alemania",
     "DAAD Study Scholarships for STEM. Abre ~1 jun y cierra ~3 sep 2027. Inicio octubre 2028. 992 euros al mes. Solo maestrias sin matricula.",
     "https://www2.daad.de/deutschland/stipendium/datenbank/en/21148-scholarship-database?detail=57742130"),
    ("2027-10-06", "Cierre Chevening UK",
     "Chevening 2028/29. Abre ~inicios de agosto y cierra ~6 octubre 2027. Inicio septiembre 2028. Pide 3 mastares y oferta incondicional.",
     "https://www.chevening.org/scholarships/"),
    ("2027-10-15", "Mila: abre solicitud de supervisor (hasta 1 dic)",
     "Mila Research MSc (Canada, otono 2028). Solicitud de supervisor 15 oct-1 dic 2027 en MyMila. En paralelo, admision a UdeM/McGill/Polytechnique.",
     "https://mila.quebec/en/prospective-students-and-postdocs/research-programs/request-supervisor"),
    ("2027-10-20", "Erasmus Mundus 2028: revisar consorcios",
     "Cada consorcio abre oct-nov 2027 y cierra dic 2027-ene 2028. Candidatos: EDISS, DEAI, AISS, IPCVai, EMILDAI. Beca completa: matricula + 1400 euros al mes.",
     "https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/erasmus-mundus-joint-masters"),
    ("2027-12-15", "Cierre MBZUAI MSc IA",
     "MBZUAI MSc Artificial Intelligence (Emiratos, otono 2028). Cierre esperado ~15 dic 2027. Beca completa: matricula + 15500 AED al mes + pasaje + seguro.",
     "https://mbzuai.ac.ae/admissions/graduate-masters-admissions"),
    ("2028-01-07", "KAIST otono 2028: abre (hasta 5 feb)",
     "KAIST otono 2028: postulacion esperada ~7 ene-5 feb 2028. Alternativa si no se dio primavera 2028.",
     "https://admission.kaist.ac.kr/intl-graduate/"),
    ("2028-02-12", "GKS Corea: convocatoria",
     "Global Korea Scholarship maestria via Embajada de Corea en Peru. Ventana esperada ~feb 2028 (en 2026: 12-25 feb). Inicio septiembre 2028.",
     "https://www.studyinkorea.go.kr/"),
    # Bio + tecnologia (Erasmus Mundus): fechas esperadas del ciclo 2028 segun patron del ciclo 2027
    ("2028-02-05", "Cierre NeuroData (Brain and Data Science)",
     "Erasmus Mundus. Cierre esperado ~5 feb 2028 (en el ciclo 2027 fue 5 feb). Ventana ~nov 2027-feb 2028. Admite grado en ciencias exactas, ingenieria y CS. Beca completa 1400 euros al mes.",
     "https://neurodata-master.org/"),
    ("2028-02-27", "Cierre EMMBIOME (Biomedical Engineering)",
     "Erasmus Mundus. Cierre esperado ~27 feb 2028 (patron nov-feb; el 27 feb de 2026 cerro la llamada 2026-28). Acepta Computer Engineering & Informatics e ingenierias.",
     "https://emmbiome.eu/"),
    ("2028-03-06", "Cierre imAGEin (Biology of Ageing)",
     "Erasmus Mundus. Ventana esperada ene-mar 2028 (en el ciclo 2027: 6 ene-6 mar). Admite bachelor STEM de 180 ECTS; tracks biomedicos y computacionales.",
     "https://life.univ-cotedazur.eu/international/imagein/application-and-registration-to-emjm-imagein"),
    ("2028-03-15", "Cierre MICROSCOM (Microscopy with AI)",
     "Erasmus Mundus. Primera cohorte sept 2027; para sept 2028 revisar convocatoria a inicios de 2028 (en 2027 cerro 15 mar). Bachelor STEM, minimo 2:2, IELTS.",
     "https://microscom.eu/apply"),
]


def esc(s: str) -> str:
    return s.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;").replace("\n", "\\n")


def fold(line: str, limit: int = 75) -> str:
    """Pliega una linea a <= 75 octetos segun RFC 5545."""
    out = []
    cur = line.encode("utf-8")
    first = True
    while len(cur) > (limit if first else limit - 1):
        take = limit if first else limit - 1
        chunk = cur[:take]
        while chunk.decode("utf-8", "ignore").encode("utf-8") != chunk and take > 1:
            take -= 1
            chunk = cur[:take]
        out.append(("" if first else " ") + chunk.decode("utf-8"))
        cur = cur[take:]
        first = False
    if cur:
        out.append(("" if first else " ") + cur.decode("utf-8"))
    return "\r\n".join(out)


def main() -> None:
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Hermes Agent//Becas maestria//ES",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:Becas maestria 2027-2028",
        "X-WR-CALDESC:Fechas esperadas para aplicar a becas de maestria en 2027 y mudarse en 2028. Confirmar al publicarse cada convocatoria.",
        "X-WR-TIMEZONE:America/Lima",
    ]
    for i, (d, summary, desc, url) in enumerate(events, 1):
        y, m, dd = map(int, d.split("-"))
        start = date(y, m, dd)
        end = start + timedelta(days=1)
        lines += [
            "BEGIN:VEVENT",
            f"UID:becas-maestria-{i:02d}-{d.replace('-', '')}@hermes.local",
            "DTSTAMP:20261223T000000Z",
            f"DTSTART;VALUE=DATE:{start.strftime('%Y%m%d')}",
            f"DTEND;VALUE=DATE:{end.strftime('%Y%m%d')}",
            f"SUMMARY:{esc(summary)}",
            f"DESCRIPTION:{esc(desc)}",
            f"URL:{url}",
            "TRANSP:TRANSPARENT",
            "BEGIN:VALARM",
            "TRIGGER:-P2D",
            "ACTION:DISPLAY",
            f"DESCRIPTION:{esc(summary)}",
            "END:VALARM",
            "END:VEVENT",
        ]
    lines.append("END:VCALENDAR")
    print("\r\n".join(fold(l) for l in lines))


if __name__ == "__main__":
    main()

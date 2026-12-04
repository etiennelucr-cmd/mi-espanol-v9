"""Calendar presentation; dates and closures remain defined in school.py."""
import calendar
import html
from school import closed
DAYS=('Lun','Mar','Mer','Jeu','Ven','Sam','Dim')
LONG_DAYS=('Lundi','Mardi','Mercredi','Jeudi','Vendredi','Samedi','Dimanche')
MONTHS=('janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre')
def today_label(today,leaves):
    reason=closed(today,leaves) or 'Jour de classe'
    return f'**Aujourd’hui : {LONG_DAYS[today.weekday()]} {today.day} {MONTHS[today.month-1]} {today.year}** · {reason}'

def calendar_html(month,today,leaves):
    out=['''<style>
    .schoolcal {width:100%; table-layout:fixed; border-collapse:separate; border-spacing:4px; font-size:.86rem;}
    .schoolcal th {text-align:center; font-weight:500; opacity:.75; padding:4px 0;}
    .schoolcal td {border:1px solid #8883; border-radius:8px; padding:7px 4px; height:58px; vertical-align:top; text-align:center;}
    .schoolcal td.empty {border:0;}
    .schoolcal td.rest {background:#8881;}
    .schoolcal td.today {background:#8751a5; color:white; border:2px solid #8751a5; font-weight:700;}
    .schoolcal td span {display:block; font-size:.72rem;}
    .schoolcal .today span {color:white;}
    @media(max-width:600px){.schoolcal{border-spacing:2px;font-size:.78rem}.schoolcal td{padding:5px 1px;height:48px}.schoolcal td span{font-size:.6rem}}
    </style>''',f'<div style="font-weight:600;margin:6px 0">{MONTHS[month.month-1].capitalize()} {month.year}</div>', '<table class="schoolcal" aria-label="Calendrier scolaire"><thead><tr>']
    out.extend(f'<th scope="col">{name}</th>' for name in DAYS)
    out.append('</tr></thead><tbody>')
    for week in calendar.Calendar().monthdatescalendar(month.year,month.month):
        out.append('<tr>')
        for d in week:
            if d.month!=month.month:
                out.append('<td class="empty"></td>');continue
            reason=closed(d,leaves)
            status=reason or 'Jour de classe'
            icon='🎄' if reason=='Noël' else '🏖️' if reason else '🏫'
            is_today=d==today
            css='rest' if reason else 'classday'
            if is_today:css+=' today'
            aria=' aria-current="date"' if is_today else ''
            tag='<span>Aujourd’hui</span>' if is_today else ''
            out.append(f'<td class="{css}"{aria} title="{html.escape(status,quote=True)}">{d.day} {icon}{tag}</td>')
        out.append('</tr>')
    out.append('</tbody></table>')
    return ''.join(out)

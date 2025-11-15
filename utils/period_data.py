from datetime import date, datetime, timedelta, time
from dateutil.relativedelta import relativedelta
from rest_framework.response import Response

def get_period_ranges(request):
    """
    Récupère les bornes temporelles (période actuelle et précédente)
    en fonction des paramètres 'type', 'year' et 'month' du request.

    Retourne :
    {
        'type': 'month' | 'year',
        'year': int,
        'month': int | None,
        'start_current_dt': datetime,
        'end_current_dt': datetime,
        'start_previous_dt': datetime,
        'end_previous_dt': datetime
    }
    ou bien un objet Response en cas d’erreur de validation.
    """
    reports_type = request.query_params.get('type', 'month').lower()
    year = request.query_params.get('year')
    month = request.query_params.get('month')

    today = datetime.today()

    # Valeurs par défaut
    year = int(year) if year else today.year

    if reports_type == 'month':
        month = int(month) if month else today.month

        if not (1 <= month <= 12):
            return Response(
                {"error": "Le paramètre 'month' doit être entre 1 et 12."},
                status=400
            )

        start_current = date(year, month, 1)
        end_current = (start_current + relativedelta(months=1)) - timedelta(days=1)

        # Mois précédent
        start_previous = start_current - relativedelta(months=1)
        end_previous = (start_previous + relativedelta(months=1)) - timedelta(days=1)

    elif reports_type == 'year':
        start_current = date(year, 1, 1)
        end_current = date(year, 12, 31)

        start_previous = date(year - 1, 1, 1)
        end_previous = date(year - 1, 12, 31)
        
    else:
        return Response(
            {"error": "Le paramètre 'type' doit être 'month' ou 'year'."},
            status=400
        )

    # Conversion en datetime complet
    start_current_dt = datetime.combine(start_current, time.min)
    end_current_dt = datetime.combine(end_current, time.max)
    start_previous_dt = datetime.combine(start_previous, time.min)
    end_previous_dt = datetime.combine(end_previous, time.max)

    return {
        "type": reports_type,
        "year": year,
        "month": month if reports_type == "month" else None,
        "start_current_dt": start_current_dt,
        "end_current_dt": end_current_dt,
        "start_previous_dt": start_previous_dt,
        "end_previous_dt": end_previous_dt,
    }

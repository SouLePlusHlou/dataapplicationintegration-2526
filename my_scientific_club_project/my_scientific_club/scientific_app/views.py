from django.shortcuts import render

def roi_calculator(request):
    resultaat = None

    if request.method == 'POST':
        try:
            investering = float(request.POST['investering'])
            opbrengst = float(request.POST['opbrengst'])

            netto_winst = opbrengst - investering
            roi = (netto_winst / investering) * 100
            winstmarge = (netto_winst / opbrengst) * 100

            resultaat = {
                'netto_winst': round(netto_winst, 2),
                'roi': round(roi, 2),
                'winstmarge': round(winstmarge, 2),
                'investering': investering,
                'opbrengst': opbrengst,
            }
        except (ValueError, ZeroDivisionError):
            resultaat = {'fout': 'Ongeldige invoer. Controleer uw waarden.'}

    return render(request, 'scientific_app/roi_form.html', {'resultaat': resultaat})
import json
from django.http import JsonResponse
from collections import Counter # Simulación de conteo de datos

# Esta es una simulación del resumen de tu dataset NSL-KDD
# En un proyecto real, cargarías el DataFrame (pandas) y harías la agrupación real.
def chart_data_api(request):
    # Simulación de datos basados en protocol_type y class
    data_points = {
        'protocol_type': ['tcp', 'udp', 'icmp', 'tcp', 'udp', 'tcp', 'icmp', 'tcp'],
        'attack_class': ['normal', 'dos', 'normal', 'probe', 'r2l', 'normal', 'u2r', 'dos']
    }
    
    protocol_counts = dict(Counter(data_points['protocol_type']))
    attack_counts = dict(Counter(data_points['attack_class']))

    data = {
        'protocols': list(protocol_counts.keys()),
        'protocol_values': list(protocol_counts.values()),
        'attack_labels': list(attack_counts.keys()),
        'attack_values': list(attack_counts.values()),
    }
    
    return JsonResponse(data, safe=False)

def dashboard_view(request):
    return render(request, 'dashboard.html')
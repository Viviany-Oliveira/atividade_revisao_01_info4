
from django.shortcuts import render

# Respostas corretas (hardcoded)
respostas_certas = {
    'pergunta1': 'b',
    'pergunta2': 'c',
    'pergunta3': 'a'
}

def inicial(request):
    return render(request, 'index.html')

def correcao(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        resp1 = request.POST.get('pergunta1')
        resp2 = request.POST.get('pergunta2')
        resp3 = request.POST.get('pergunta3')
        
        # Verifica cada resposta
        resultado = {
            'pergunta1': 'ACERTOU' 
            if resp1 == respostas_certas['pergunta1'] 
            else 'ERROU',
            'pergunta2': 'ACERTOU' if resp2 == respostas_certas['pergunta2'] else 'ERROU',
            'pergunta3': 'ACERTOU' if resp3 == respostas_certas['pergunta3'] else 'ERROU'
        }
        
        context = {
            'nome': nome,
            'resultado1': resultado['pergunta1'],
            'resultado2': resultado['pergunta2'],
            'resultado3': resultado['pergunta3']
        }
        
        return render(request, 'correcao.html', context)
    
    return render(request, 'index.html')
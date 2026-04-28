def especialidadesTop(consultas):
    cont = {}
    for c in consultas:
        esp = c['especialidade']
        if esp not in cont:
            cont[esp] = 0
        cont[esp] += 1
    maior_esp = ''
    max_valor = -1
    for esp in cont:
        if cont[esp] > max_valor:
            max_valor = cont[esp]
            maior_esp = esp
    return maior_esp
def main():
    consultar = [
        {'paciente': 'Ana', 'especialidade': 'Cardiologia'},
        {'paciente': 'Pedro', 'especialidade': 'Ortopedia'},
        {'paciente': 'Clara', 'especialidade': 'Cardiologia'},
        {'paciente': 'Alberto', 'especialidade': 'Ortopedia'},
        {'paciente': 'Carlos', 'especialidade': 'Fisioterapia'}]
    print(especialidadesTop(consultar))

main()
from flask import Flask, jsonify
from datetime import datetime
from dateutil.relativedelta import relativedelta
app = Flask(__name__)

@app.route('/validade/<valor>/<tipo>')
# valor ==> 1, 20, 300
# tipo ==> dias, semanas, meses ou anos
def validade(valor, tipo):
    """
    API para calcular a data de validade de algum produto

    ## Endpoint:
        GET /validade/<valor>/<tipo>

    ## Parâmetros:
        :param valor: Valor a ser calculado (exemplo: 20)
        :param tipo: Tipo do valor em: (dias, semanas, meses ou anos)


    ## Retorna (JSON):
        prazo_final = {

            "válido_até": prazo,
            "quantidade": valor,
            "tipo": tipo,
            "a_partir_de": data_atual
        }
    """
    try:
        data_atual = datetime.now() #usando a função datetime.now() dentro da uma variável para não chamá-la várias vezes

    # verificando e somando a data atual com a quantidade de d/s/m/a que determina a validade
    # (d/s/m/a ==> dias, semanas, meses e anos)

        if tipo == 'dias':
            data_vencimento = data_atual + relativedelta(days=int(valor))
        elif tipo == 'meses':
            data_vencimento = data_atual + relativedelta(months=int(valor))
        elif tipo == 'semanas':
            data_vencimento = data_atual + relativedelta(weeks=int(valor))
        elif tipo == 'anos':
            data_vencimento = data_atual + relativedelta(years=int(valor))

    #mudando o formato de exibição da data para a maneira brasileira comum
        prazo = data_vencimento.strftime('%d/%m/%Y')

        prazo_final = {

            "válido_até": prazo,
            "quantidade": valor,
            "tipo": tipo,
            "a_partir_de": data_atual
        }
        return jsonify (prazo_final), 200

    except ValueError as e:
        erro = {
            "message": str(e)
        }

        return jsonify(erro), 400


if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0", port=5003)
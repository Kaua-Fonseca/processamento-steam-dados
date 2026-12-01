from dash import Dash

from componentes.layout import criar_layout
import callbacks  # noqa: F401  


app = Dash(title='Painel de Jogos da Steam')
server = app.server  

app.layout = criar_layout()

if __name__ == '__main__':
    app.run(debug=True)

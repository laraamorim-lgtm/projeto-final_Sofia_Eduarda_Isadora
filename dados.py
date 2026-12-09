nome_bichinho = "Pipo"
moedas = 100

status = [100, 100, 100, 100]

itens = [
    [1, "Ração simples", "comida", 10, 20],
    [2, "Ração especial", "comida", 18, 35],
    [3, "Cuscuz com Ovo", "comida", 7, 12],
    [4, "Orelha de Pau", "comida", 5, 10],
    [5, "Bolo de Paçoca", "comida", 15, 25],
    [6, "Milho", "comida", 8, 15],
    [7, "Pamonha", "comida", 12, 22],
    [8, "Sopa", "comida", 14, 25],
    [9, "Pipoca", "comida", 11, 20],
    [10, "Banana", "comida", 6, 10],
    [11, "Bola", "brinquedo", 12, 15],
    [12, "Corda", "brinquedo", 10, 12],
    [13, "Ioiô", "brinquedo", 15, 18],
    [14, "Carrinho", "brinquedo", 20, 22],
    [15, "Pião", "brinquedo", 8, 10],
    [16, "Quebra-cabeça", "brinquedo", 25, 25],
    [17, "Boneca", "brinquedo", 18, 20],
    [18, "Tambor", "brinquedo", 16, 18],
    [19, "Bolhas de Sabão", "brinquedo", 9, 12],
    [20, "Pipa", "brinquedo", 14, 16],
    [21, "Sabonete", "higiene", 8, 20],
    [22, "Shampoo", "higiene", 12, 30],
    [23, "Escova", "higiene", 7, 15],
    [24, "Toalha", "higiene", 10, 18],
    [25, "Perfume", "higiene", 14, 22],
    [26, "Banheira", "higiene", 30, 40],
    [27, "Pente", "higiene", 6, 12],
      [28, "Lenço", "higiene", 5, 10],
    [29, "Creme", "higiene", 13, 20],
    [30, "Escova macia", "higiene", 9, 16],
    [31, "Cama pequena", "descanso", 25, 30],
    [32, "Travesseiro", "descanso", 12, 15],
    [33, "Cobertor", "descanso", 18, 22],
    [34, "Luminária", "descanso", 20, 10],
    [35, "Almofada", "descanso", 14, 18],
    [36, "Música calma", "descanso", 16, 20],
    [37, "Café da manhã", "comida", 13, 22],
    [38, "Cupcake", "comida", 9, 14],
    [39, "Suco", "comida", 6, 10],
    [40, "Mingau", "comida", 8, 16],
    [41, "Skate de brinquedo", "brinquedo", 22, 24],
    [42, "Livro ilustrado", "brinquedo", 17, 19],
    [43, "Balão", "brinquedo", 5, 8],
    [44, "Patins", "brinquedo", 28, 28],
    [45, "Kit de pintura", "brinquedo", 24, 26],
    [46, "Sabão", "higiene", 7, 14],
    [47, "Esponja", "higiene", 6, 12],
    [48, "Colchonete", "descanso", 21, 25],
    [49, "Máscara de dormir", "descanso", 11, 15],
    [50, "Caixa de música", "descanso", 26, 28]
]

inventario = [[1, 2], [11, 1], [21, 1]]

def limitar_status():

    for i in range(len(status)):
        if status[i] < 0:
            status[i] = 0
        elif status[i] > 100:
            status[i] = 100

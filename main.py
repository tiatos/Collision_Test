from pygame.locals import *
from sys import exit
from math import floor

def colisao(vel_inicial,vel_outro,massa_mesmo,massa_outro):
    vel_final = (((massa_mesmo - massa_outro) / (massa_mesmo + massa_outro)) * vel_inicial) + (((2 * massa_outro) / (massa_mesmo + massa_outro)) * vel_outro)
    return vel_final

pg.init()
fonte = pg.font.SysFont('arial', 30)
count = 0

# Característica Janela
largura = 800
altura = 640
tela = pg.display.set_mode((largura, altura))
pg.display.set_caption("Teste colisão Quadrados")

# Características Quadrados
vel_1: float = float(input("Qual a velociade inicial do quadrado 1?"))
vel_2: float = (-1)*float(input("Qual a velociade inicial do quadrado 2?"))

massa_1: float = float(input("Qual a massa do quadrado 1?"))
massa_2: float = float(input("Qual o massa do quadrado 2?"))

lado_1: int = int(input("Qual o tamanho do lado do quadrado 1?"))
lado_2: int = int(input("Qual o tamanho do lado do quadrado 2?"))

y_quadrado_1 = (altura/2)-(lado_1/2)
y_quadrado_2 = (altura/2)-(lado_2/2)
x_quadrado_1 = 1
x_quadrado_2 = (largura-1)-lado_2
clock = pg.time.Clock()
while True:
    tela.fill((0, 0, 0))
    dt = clock.tick(60)/1000
    contagem: str = f"Colisões entre quadrados: {count}"
    velocidades: str = f"Velocidades(km/h): Quadrado 1: {vel_1: .2f} // Quadrado 2: {vel_2: .2f}"
    texto_contagem = fonte.render(contagem, 1, (255, 255, 255))
    texto_velocidade = fonte.render(velocidades, 1, (255, 255, 255))
    for event in pg.event.get():
        if event.type == QUIT :
            pg.quit()
            exit()

    quadrado_1 = pg.draw.rect(tela, (0, 125, 125), (x_quadrado_1,y_quadrado_1,lado_1,lado_1))
    quadrado_2 = pg.draw.rect(tela, (0, 255, 0), (x_quadrado_2,y_quadrado_2,lado_2,lado_2))

    # Parede esquerda
    if x_quadrado_1 < 0:
        x_quadrado_1 = 0
        vel_1 *= -1
    if x_quadrado_2 < x_quadrado_1:
        print("Quadrados no lado errado")
        x_quadrado_1, x_quadrado_2 = x_quadrado_2, x_quadrado_1

    # Parede direita
    if x_quadrado_2 + lado_2 > largura-1:
        x_quadrado_2 = (largura-1) - lado_2
        vel_2 *= -1

    # Atualização posição
    x_quadrado_1 += float(vel_1) * dt
    x_quadrado_2 += float(vel_2) * dt

    # Atualização Velocidades && Colisão Quadrados
    if x_quadrado_1 + lado_1 >= x_quadrado_2 :
        if massa_1 < massa_2:
            x_quadrado_1_final = x_quadrado_1 - lado_2/2
            x_quadrado_1 = x_quadrado_1_final
        elif massa_2 < massa_1:
            x_quadrado_2_final = x_quadrado_2 + lado_1/2
            x_quadrado_2 = x_quadrado_2_final
        else:
            x_quadrado_1_final = x_quadrado_1 - lado_2 / 2
            x_quadrado_2_final = x_quadrado_2 + lado_1 / 2
            x_quadrado_1 = x_quadrado_1_final
            x_quadrado_2 = x_quadrado_2_final

        vel_1_final = colisao(vel_1,vel_2,massa_1,massa_2)
        vel_2_final = colisao(vel_2,vel_1,massa_2,massa_1)
        vel_1 = vel_1_final
        vel_2 = vel_2_final
        count += 1
        print(f"{count=}"
              f"    {vel_1=: .3f}"
              f"    {vel_2=: .3f}"
              f"\n")

    # Print Textos na Tela
    tela.blit(texto_contagem, (int(floor(largura/3)), 5))
    tela.blit(texto_velocidade, (int(floor(largura/10)),40))
    pg.display.update()


from PIL import Image
from PIL.ImageShow import show


class AbrindoImagem:
    def __init__(self, caminho):
        self.imagem = Image.open(caminho)

    def info(self):
        print(self.imagem.format)
        print(self.imagem.mode)
        print(self.imagem.size)
        show(self.imagem)
        novamococo = self.imagem.convert('RGB')
        novamococo.save("I_am_Mococo!.png")
        logomococo = self.imagem.copy()
        logomococo.resize((256, 256))
        logomococo.save("LogoMococo.ico")


def main():
    img = AbrindoImagem("Mococo.png")
    img.info()

if __name__ == "__main__":
    main()
import scrapy
class Chip7Item(scrapy.Item):
    nome=scrapy.Field()
    preco=scrapy.Field()
    imagem_url=scrapy.Field()
    disponibilidade=scrapy.Field()
    codigo=scrapy.Field()
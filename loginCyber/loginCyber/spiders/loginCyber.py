import json
import scrapy
from scrapy_playwright.page import PageMethod
from scrapy import Selector
import glob

class CyberSpider(scrapy.Spider):
    name="loginCyber"
    allowed_domains=["cybermadeira.com"]
    SELECIONAR_EMAIL="input[aria-label='Email']" 
    SELECIONAR_PASSWORD="input[aria-label='Senha']"
    SELECIONAR_BUTAO="button:has-text('Entrar')"
    SELECIONAR_COOKIES = "#cookieAccept"
    SELECIONAR_PUBLICAR ="text='Publicar um classificado'"
    SELECIONAR_OPTIONS=".q-select__focus-target"
    SELECIONAR_IMOBILIARIO=".q-item__label >> text='Imobiliário'"
    SELECIONAR_TIPO=".q-item__label >> text='Venda, arrendamento de imóveis'"
    SELECIONAR_REFERENCIA = "div.q-field__control input[type='text']"
    SELECIONAR_APARTAMENTO=".q-item__label >> text='Apartamento'"
    SELECIONAR_ESCRITORIO=".q-item__label >> text='Escritório'"
    SELECIONAR_GARAGEM=".q-item__label >> text='Garagem,estacionamento'"
    SELECIONAR_HERDADE=".q-item__label >> text='Herdade e Quinta'"
    SELECIONAR_MORADIA=".q-item__label >> text='Moradia'"
    SELECIONAR_NEGOCIOS=".q-item__label >> text='Negocios'"
    SELECIONAR_PENTHOUSE=".q-item__label >> text='Penthouse'"
    SELECIONAR_PREDIO=".q-item__label >> text='Prédio'"
    SELECIONAR_QUARTO=".q-item__label >> text='Quarto'"
    SELECIONAR_TERRENO=".q-item__label >> text='Terreno'"
    SELECIONAR_OUTROS_TIPOLOGIA=".q-item__label >> text='Outros'"
    SELECIONAR_T0=".q-item__label >> text='T0'"
    SELECIONAR_T1=".q-item__label >> text='T1'"
    SELECIONAR_T2=".q-item__label >> text='T2'"
    SELECIONAR_T3=".q-item__label >> text='T3'"
    SELECIONAR_T4=".q-item__label >> text='T4'"
    SELECIONAR_T5=".q-item__label >> text='T5'"
    SELECIONAR_T6=".q-item__label >> text='T6'"
    SELECIONAR_T7=".q-item__label >> text='T7 ou Superior'"
    SELECIONAR_TRESPASSE=".q-item__label >> text='Trespasse'"
    SELECIONAR_ARRENDAMENTO=".q-item__label >> text='para Arrendamento'"
    SELECIONAR_FERIAS=".q-item__label >> text='para Férias'"
    SELECIONAR_VENDA=".q-item__label >> text='para Venda'"
    SELECIONAR_ABRUTA="input.q-field__native[type='number']"
    SELECIONAR_AUTIL="input.q-field__native[type='number']"
    SELECIONAR_ATERRENO="input.q-field__native[type='number']"
    SELECIONAR_ANO="input.q-field__native[type='number']"
    SELECIONAR_A=".q-item__label >> text='A'"
    SELECIONAR_Am=".q-item__label >> text='A+'"
    SELECIONAR_B=".q-item__label >> text='B'"
    SELECIONAR_Bm=".q-item__label >> text='B-'"
    SELECIONAR_C=".q-item__label >> text='C'"
    SELECIONAR_D=".q-item__label >> text='D'"
    SELECIONAR_E=".q-item__label >> text='E'"
    SELECIONAR_F=".q-item__label >> text='F'"
    SELECIONAR_G=".q-item__label >> text='G'"
    SELECIONAR_MODERNA=".q-item__label >> text='Moderna'"
    SELECIONAR_RUSTICA=".q-item__label >> text='Rústica'"
    SELECIONAR_TRADICIONAL=".q-item__label >> text='Tradicional'"
    SELECIONAR_ANDAR_1=".q-item__label >> text='1'"
    SELECIONAR_ANDAR_2=".q-item__label >> text='2'"
    SELECIONAR_ANDAR_3=".q-item__label >> text='3'"
    SELECIONAR_ANDAR_4=".q-item__label >> text='4'"
    SELECIONAR_ANDAR_5=".q-item__label >> text='5'"
    SELECIONAR_STATUS_CONSTRUCAO=".q-item__label >> text='Em Construção'"
    SELECIONAR_STATUS_ACABAMENTO=".q-item__label >> text='Em Fase de Acabamentos'"
    SELECIONAR_STATUS_PROJETO=".q-item__label >> text='Em Fase de Projecto'"
    SELECIONAR_STATUS_RECUPERACAO=".q-item__label >> text='Em Recuperação'"
    SELECIONAR_STATUS_NOVO=".q-item__label >> text='Novos'"
    SELECIONAR_STATUS_RECUPERAR=".q-item__label >> text='Por Recuperar'"
    SELECIONAR_STATUS_PRONTO=".q-item__label >> text='Prontos a Habitar'"
    SELECIONAR_STATUS_RECUPERADO=".q-item__label >> text='Recuperado'"
    SELECIONAR_STATUS_USADO=".q-item__label >> text='Usados'"
    SELECIONAR_CHECKBOX_CAMPO = ".q-checkbox:has-text('Campo') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_CIDADE = ".q-checkbox:has-text('Cidade') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_FLORESTA = ".q-checkbox:has-text('Floresta') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_MAR = ".q-checkbox:has-text('Mar') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_MONTANHA = ".q-checkbox:has-text('Montanha') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_SEM_VISTA = ".q-checkbox:has-text('Sem Vista') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_CHURRASCARIA = ".q-checkbox:has-text('Churrascaria') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_ELEVADOR = ".q-checkbox:has-text('Elevador') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_GARAGEM = ".q-checkbox:has-text('Garagem') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_JACUZZI = ".q-checkbox:has-text('Jacuzzi') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_LAREIRA = ".q-checkbox:has-text('Lareira') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_PISCINA = ".q-checkbox:has-text('Piscina') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_ORI_ESTE=".q-checkbox:has-text('Este') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_ORI_NORTE=".q-checkbox:has-text('Norte') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_ORI_OESTE=".q-checkbox:has-text('Oeste') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_ORI_SUL=".q-checkbox:has-text('Sul') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_AEROPORTO = ".q-checkbox:has-text('Aeroporto') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_BOMBEIROS = ".q-checkbox:has-text('Bombeiros') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_CENTRO_COMERCIAL = ".q-checkbox:has-text('Centro Comercial') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_CENTRO_SAUDE = ".q-checkbox:has-text('Centro de Saúde') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_CLINICA = ".q-checkbox:has-text('Clínica') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_ESCOLAS = ".q-checkbox:has-text('Escolas') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_FARMACIA = ".q-checkbox:has-text('Farmácia') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_GOLFE = ".q-checkbox:has-text('Golfe') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_HOSPITAL = ".q-checkbox:has-text('Hospital') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_JARDINS = ".q-checkbox:has-text('Jardins') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_JARDINS_INFANCIA = ".q-checkbox:has-text(\"Jardins d'infância\") .q-checkbox__inner"
    SELECIONAR_CHECKBOX_MERCADO = ".q-checkbox:has-text('Mercado') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_PADARIA = ".q-checkbox:has-text('Padaria') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_POLICIA = ".q-checkbox:has-text('Polícia') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_PORTO = ".q-checkbox:has-text('Porto') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_PRAIA = ".q-checkbox:has-text('Praia') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_RESTAURANTES = ".q-checkbox:has-text('Restaurantes') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_TRANSPORTES = ".q-checkbox:has-text('Transportes') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_UNIVERSIDADE = ".q-checkbox:has-text('Universidade') .q-checkbox__inner"
    SELECIONAR_CHECKBOX_VIA_RAPIDA = ".q-checkbox:has-text('Via Rápida') .q-checkbox__inner"
    SELECIONAR_DESCRICAO="textarea.q-field__native.q-placeholder"
    SELECIONAR_PRECO=".q-field:has(small:text('€')) input[type='number']"   
    SELECIONAR_GRAVAR = "button:has-text('Gravar')"
    SELECIONAR_FOTOS="input[type='file'][accept='.jpg, .jpeg']"
    SELECIONAR_FECHAR = "button:has-text('Fechar')"
    SELECIONAR_ENVIAR_FOTO ="button:has(.q-icon.material-icons:text-is('send'))"
    TIMEOUT=3000
    def start_requests(self):
        with open("imovel.json","r",encoding="utf-8") as f:
            dados=json.load(f)
        self.email=input("Digite o seu email: ") 
        self.password=input("Digite o seu password: ") 
        self.referencia = dados["referencia"]
        self.tipo_imovel = dados["tipo_imovel"]
        self.tipologia = dados["tipologia"]
        self.negocio = dados["negocio"]
        self.aBruta = dados["aBruta"]
        self.aUtil = dados["aUtil"]
        self.aTerreno = dados["aTerreno"]
        self.ano = dados["ano"]
        self.energia = dados["energia"]
        self.construcao = dados["construcao"]
        self.andar = dados["andar"]
        self.status = dados["status"]
        self.vista = dados["vista"]
        self.equipamentos = dados["equipamentos"]
        self.orientacao = dados["orientacao"]
        self.proximo = dados["proximo"]
        self.descricao = dados["descricao"]
        self.preco = dados["preco"]
        self.fotos = glob.glob(dados["fotos"] + "/*.*")
        self.url = "https://www.cybermadeira.com/account/home"
        yield scrapy.Request(
            self.url,
            meta={
                "playwright":True,
                "playwright_include_page":True,
                "playwright_context_kwargs": {
                    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"
                },
                "playwright_page_methods":[
                    PageMethod("wait_for_load_state", "domcontentloaded")
                ],
                "pagina":1
            },
            callback=self.login,
        )
    async def login(self,response):
        page=response.meta["playwright_page"]
        await page.wait_for_selector(self.SELECIONAR_COOKIES, timeout=3000)
        await page.click(self.SELECIONAR_COOKIES)
        await page.fill(self.SELECIONAR_EMAIL, self.email)
        await page.fill(self.SELECIONAR_PASSWORD, self.password)
        await page.click(self.SELECIONAR_BUTAO)
        async for item in self.publicar(page):
            yield item    
    async def publicar(self,page):
        await page.click(self.SELECIONAR_PUBLICAR,timeout=self.TIMEOUT)
        await page.click(self.SELECIONAR_OPTIONS,timeout=self.TIMEOUT)
        await page.click(self.SELECIONAR_IMOBILIARIO)
        options1=page.locator(self.SELECIONAR_OPTIONS).nth(1)
        await options1.click(timeout=self.TIMEOUT)
        await page.click(self.SELECIONAR_TIPO,timeout=self.TIMEOUT)
        await page.fill(self.SELECIONAR_REFERENCIA,self.referencia)
        options2=page.locator(self.SELECIONAR_OPTIONS).nth(2)
        await options2.click(timeout=self.TIMEOUT)
        match self.tipo_imovel:
            case "Apartamento":
                await page.click(self.SELECIONAR_APARTAMENTO)
            case "Escritório":
                await page.click(self.SELECIONAR_ESCRITORIO)
            case "Garagem,estacionamento":
                await page.click(self.SELECIONAR_GARAGEM)
            case "Herdade e Quinta":
                await page.click(self.SELECIONAR_HERDADE)
            case "Moradia":
                await page.click(self.SELECIONAR_MORADIA)
            case "Negocios":
                await page.click(self.SELECIONAR_NEGOCIOS)
            case "Penthouse":
                await page.click(self.SELECIONAR_PENTHOUSE)
            case "Prédio":
                await page.click(self.SELECIONAR_PREDIO)
            case "Quarto":
                await page.click(self.SELECIONAR_QUARTO)
            case "Terreno":
                await page.click(self.SELECIONAR_TERRENO)
        options3=page.locator(self.SELECIONAR_OPTIONS).nth(3)
        await options3.click(timeout=self.TIMEOUT)  
        match self.tipologia:
            case "Outros":
                await page.click(self.SELECIONAR_OUTROS_TIPOLOGIA)
            case "T0":
                await page.click(self.SELECIONAR_T0)
            case "T1":
                await page.click(self.SELECIONAR_T1)
            case "T2":
                await page.click(self.SELECIONAR_T2)
            case "T3":
                await page.click(self.SELECIONAR_T3)
            case "T4":
                await page.click(self.SELECIONAR_T4)
            case "T5":
                await page.click(self.SELECIONAR_T5)
            case "T6":
                await page.click(self.SELECIONAR_T6)
            case "T7 ou Superior":
                await page.click(self.SELECIONAR_T7) 
        options4=page.locator(self.SELECIONAR_OPTIONS).nth(4)
        await options4.click(timeout=self.TIMEOUT)  
        match self.negocio:
            case "Trespasse":
                await page.click(self.SELECIONAR_TRESPASSE)
            case "Arrendamento":
                await page.click(self.SELECIONAR_ARRENDAMENTO)
            case "Férias":
                await page.click(self.SELECIONAR_FERIAS)
            case "Venda":
                await page.click(self.SELECIONAR_VENDA)
        await page.fill(self.SELECIONAR_ABRUTA,self.aBruta)
        area1=page.locator(self.SELECIONAR_AUTIL).nth(1)
        await area1.fill(self.aUtil)        
        area2=page.locator(self.SELECIONAR_AUTIL).nth(2)
        await area2.fill(self.aTerreno)
        area3=page.locator(self.SELECIONAR_ANO).nth(3)
        await area3.fill(self.ano)
        options5=page.locator(self.SELECIONAR_OPTIONS).nth(5)
        await options5.click(timeout=self.TIMEOUT)  
        match self.energia:
            case "A":
                await page.click(self.SELECIONAR_A)
            case "A+":
                await page.click(self.SELECIONAR_Am)
            case "B":
                await page.click(self.SELECIONAR_B)
            case "B-":
                await page.click(self.SELECIONAR_Bm)        
            case "C":
                await page.click(self.SELECIONAR_C)
            case "D":
                await page.click(self.SELECIONAR_D)
            case "E":
                await page.click(self.SELECIONAR_E)  
            case "F":
                await page.click(self.SELECIONAR_F)
            case "G":
                await page.click(self.SELECIONAR_G)
        options6=page.locator(self.SELECIONAR_OPTIONS).nth(6)
        await options6.click(timeout=self.TIMEOUT)  
        match self.construcao:
            case "Moderna":
                await page.click(self.SELECIONAR_MODERNA)
            case "Rústica":
                await page.click(self.SELECIONAR_RUSTICA)
            case "Tradicional":
                await page.click(self.SELECIONAR_TRADICIONAL) 
        options7=page.locator(self.SELECIONAR_OPTIONS).nth(7)
        await options7.click(timeout=self.TIMEOUT)  
        match self.andar:
            case "1":
                await page.click(self.SELECIONAR_ANDAR_1)
            case "2":
                await page.click(self.SELECIONAR_ANDAR_2)
            case "3":
                await page.click(self.SELECIONAR_ANDAR_3)
            case "4":
                await page.click(self.SELECIONAR_ANDAR_4)
            case "5":
                await page.click(self.SELECIONAR_ANDAR_5)  
        options8=page.locator(self.SELECIONAR_OPTIONS).nth(8)
        await options8.click(timeout=self.TIMEOUT)
        match self.status:
            case "Em Construção":
                await page.click(self.SELECIONAR_STATUS_CONSTRUCAO)
            case "Em Fase de Acabamentos":
                await page.click(self.SELECIONAR_STATUS_ACABAMENTO)
            case "Em Fase de Projecto":
                await page.click(self.SELECIONAR_STATUS_PROJETO)
            case "Em Recuperação":
                await page.click(self.SELECIONAR_STATUS_RECUPERACAO)
            case "Novos":
                await page.click(self.SELECIONAR_STATUS_NOVO)
            case "Por Recuperar":
                await page.click(self.SELECIONAR_STATUS_RECUPERAR)
            case "Prontos a Habitar":
                await page.click(self.SELECIONAR_STATUS_PRONTO)
            case "Recuperado":
                await page.click(self.SELECIONAR_STATUS_RECUPERADO)
            case "Usados":
                await page.click(self.SELECIONAR_STATUS_USADO)
        VISTAd={
            "Campo":self.SELECIONAR_CHECKBOX_CAMPO,
            "Cidade":self.SELECIONAR_CHECKBOX_CIDADE,
            "Floresta":self.SELECIONAR_CHECKBOX_FLORESTA,
            "Mar":self.SELECIONAR_CHECKBOX_MAR,
            "Montanha":self.SELECIONAR_CHECKBOX_MONTANHA,
            "Sem Vista":self.SELECIONAR_CHECKBOX_SEM_VISTA,
        }                                                    
        for item in self.vista:
            seletor=VISTAd.get(item)
            if seletor:
                await page.click(seletor,timeout=self.TIMEOUT)
            else:
                self.logger.warning("Vista não reconhecida")
        EQUIPAMENTOSd={
            "Churrascaria":self.SELECIONAR_CHECKBOX_CHURRASCARIA,
            "Elevador":self.SELECIONAR_CHECKBOX_ELEVADOR,
            "Garagem":self.SELECIONAR_CHECKBOX_GARAGEM,
            "Jacuzzi":self.SELECIONAR_CHECKBOX_JACUZZI,
            "Lareira":self.SELECIONAR_CHECKBOX_LAREIRA,
            "Piscina":self.SELECIONAR_CHECKBOX_PISCINA,
        }                                                    
        for item in self.equipamentos:
            seletor=EQUIPAMENTOSd.get(item)
            if seletor:
                await page.click(seletor,timeout=self.TIMEOUT)
            else:
                self.logger.warning("Vista não reconhecida")  
        ORIENTACAOd={
            "Este":self.SELECIONAR_CHECKBOX_ORI_OESTE,
            "Norte":self.SELECIONAR_CHECKBOX_ORI_NORTE,
            "Oeste":self.SELECIONAR_CHECKBOX_ORI_OESTE,
            "Sul":self.SELECIONAR_CHECKBOX_ORI_SUL, 
        }                                                    
        for item in self.orientacao:
            seletor=ORIENTACAOd.get(item)
            if seletor:
                await page.click(seletor,timeout=self.TIMEOUT)
            else:
                self.logger.warning("Vista não reconhecida")                  
        PROXIMOd = {
            "Aeroporto": self.SELECIONAR_CHECKBOX_AEROPORTO,
            "Bombeiros": self.SELECIONAR_CHECKBOX_BOMBEIROS,
            "Centro Comercial": self.SELECIONAR_CHECKBOX_CENTRO_COMERCIAL,
            "Centro de Saúde": self.SELECIONAR_CHECKBOX_CENTRO_SAUDE,
            "Clínica": self.SELECIONAR_CHECKBOX_CLINICA,
            "Escolas": self.SELECIONAR_CHECKBOX_ESCOLAS,
            "Farmácia": self.SELECIONAR_CHECKBOX_FARMACIA,
            "Golfe": self.SELECIONAR_CHECKBOX_GOLFE,
            "Hospital": self.SELECIONAR_CHECKBOX_HOSPITAL,
            "Jardins": self.SELECIONAR_CHECKBOX_JARDINS,
            "Jardins d'infância": self.SELECIONAR_CHECKBOX_JARDINS_INFANCIA,
            "Mercado": self.SELECIONAR_CHECKBOX_MERCADO,
            "Padaria": self.SELECIONAR_CHECKBOX_PADARIA,
            "Polícia": self.SELECIONAR_CHECKBOX_POLICIA,
            "Porto": self.SELECIONAR_CHECKBOX_PORTO,
            "Praia": self.SELECIONAR_CHECKBOX_PRAIA,
            "Restaurantes": self.SELECIONAR_CHECKBOX_RESTAURANTES,
            "Transportes": self.SELECIONAR_CHECKBOX_TRANSPORTES,
            "Universidade": self.SELECIONAR_CHECKBOX_UNIVERSIDADE,
            "Via Rápida": self.SELECIONAR_CHECKBOX_VIA_RAPIDA,
        }  
        for item in self.proximo:
            seletor=PROXIMOd.get(item)
            if seletor:
                await page.click(seletor,timeout=self.TIMEOUT)
            else:
                self.logger.warning("Vista não reconhecida")      
        await page.fill(self.SELECIONAR_DESCRICAO,self.descricao)
        await page.fill(self.SELECIONAR_PRECO, self.preco)    
        await page.click(self.SELECIONAR_GRAVAR,timeout=self.TIMEOUT)
        await page.click(self.SELECIONAR_FECHAR,timeout=self.TIMEOUT)
        for foto in self.fotos:
            await page.set_input_files(self.SELECIONAR_FOTOS, foto,timeout=self.TIMEOUT)
            await page.click(self.SELECIONAR_ENVIAR_FOTO,timeout=self.TIMEOUT) 
        async for item in self.parse(page):
            yield item
    async def parse(self,response):
       page=response.meta["playwright_page"]
       html=await page.content()
       sel = Selector(text=html)

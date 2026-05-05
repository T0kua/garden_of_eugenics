from __future__ import annotations
from configs import potato as potato_config
import random
from itertools import chain
class Genome:
    '''
    ДНК растения
    '''
    ChromosomePair : dict # {"maternal" : Chromosome, "paternal": Chromosome}
    species_config : str #ссылка на конфиг вида


    def __init__(self, plant_config):
        self.ChromosomePair = []
        self.species_config = plant_config
        for i in plant_config.plant["chromosomes"]:
            ChromosomeMaternal = [random.choice(list(gene["alleles"].keys())) for gene in i["genes"]]
            ChromosomePaternal = [random.choice(list(gene["alleles"].keys())) for gene in i["genes"]]

            if ChromosomeMaternal > ChromosomePaternal:
                ChromosomeMaternal, ChromosomePaternal = ChromosomePaternal, ChromosomeMaternal

            self.ChromosomePair.append({"maternal" : ChromosomeMaternal,"paternal" : ChromosomePaternal})


    def mutate(self, gene_name, new_allele) -> None:
        pass
    def recombine(self, maternal, paternal, crossover_points) -> None:
        pass
    def is_homozygous(gene_name) -> bool:
        pass
    def get_alleles(self, known_alleles=dict) -> tuple:
        Stringi = ""
        for chrome in range(len(self.ChromosomePair)):
            c = self.ChromosomePair[chrome]
            for i in range(len(c["maternal"])):
                if not(self.species_config.plant["chromosomes"][chrome]["genes"][i]["name"] in known_alleles):
                    Stringi += "*****  : **\n"
                else:
                    Stringi += str(self.species_config.plant["chromosomes"][chrome]["genes"][i]["name"]) + " : " + c["maternal"][i] + c["paternal"][i] + "\n"
        return Stringi[:-1]
    def get_json(self) -> dict:
        pass


class Phenotype:
    traits : dict # {"size": 100, "heat_resistance": [-1, 36.8], "stress_modifier": 2}


class Gamete:
    '''
    половая клетка
    '''
    chromosomes : list
    species : str #вид

class Plant:
    '''
    '''
    id : id #id
    genome: Genome #ген
    known_alleles : dict #прочитаные аллели
    species : str #вид растения
    growth_stade : int # стадия роста, 0 - семечко, 1 - проросток, 2 - вегетация, 3- цветение, 4 - лодоношение, 5 - созревание, 6 - смерть
    name : str #кличка
    sex : chr # M - male, F - female, B - bisexual, O - monoecious
    days_alive : int
    days_stage : int

    nitrogen : int = 0 #азот
    phosphorus : int = 0 #фосфор
    potassium : int = 0 #калий
    water_level : int = 0 #уровень воды
    health : int = 100 # % здоровья
    stress_factor : dict = dict # {"temperature_low": 1} 

    def __init__(self):
        pass


    def grown(self, enviroment, resources) -> None:
        pass


    def can_breed_with(self, order) -> bool:
        pass


    def calculate_phenotype(self, enviroment) -> Phenotype:
        pass


    def produce_gamete(self) -> Gamete:
        pass

    def known_gene(self, pos_gen) -> None:
        gene_names = [gene["name"] for gene in chain.from_iterable(chrom["genes"] for chrom in self.genome.species_config.plant["chromosomes"])][pos_gen]
        self.known_alleles.update({gene_names : "1"})
    def clone(self) -> Plant:
        return self
    def get_json(self) -> dict:
        return {
            "id" : self.id,
            "name": self.name,
            "genome" : self.genome.get_alleles(self.known_alleles),
            "species" : self.species,
            "growth_stade" : self.growth_stade,
            "sex" : self.sex,
            "days_alive" : self.days_alive,
            "days_stage" : self.days_stage,
            "known_alleles" : self.known_alleles,
            "nitrogen" : self.nitrogen,
            "phosphorus" : self.phosphorus,
            "potassium" : self.potassium,
            "water_level" : self.water_level,
            "health" : self.health,
            "stress_factor" : self.stress_factor,
        }


    @staticmethod
    def  getid():
        id = 0
        while True:
            yield id
            id += 1
    _id = getid.__func__()
        



class Potato(Plant):
    def __init__(self):
        self.id = next(self._id)
        self.name = self.id
        self.genome = Genome(potato_config)
        self.species = "Картошка"
        self.growth_stade = 0
        self.growth_stade
        self.sex = "B"
        self.days_alive = 0
        self.days_stage = 10
        self.known_alleles = {}#{"HSP60":1, "YLDD1":1}

        self.nitrogen : int = 0 #азот
        self.phosphorus : int = 0 #фосфор
        self.potassium : int = 0 #калий
        self.water_level : int = 0 #уровень воды
        self.health : int = 100 # % здоровья
        self.stress_factor : dict = dict()# {"temperature_low": 1} 
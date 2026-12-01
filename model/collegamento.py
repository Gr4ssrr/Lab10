from dataclasses import dataclass


@dataclass
class Collegamento:
    id_filiale_1: int
    id_filiale_2: int
    somma_importi: float
    num_bonifici: int

    @property
    def valore(self):
        """ Importo medio per bonifico sul collegamento """
        return self.somma_importi / self.num_bonifici

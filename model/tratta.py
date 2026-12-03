from  dataclasses import dataclass

from datetime import timedelta



@dataclass
class Tratta:
	id_tratta: int
	id_stazione1: int
	id_stazione2: int
	anno: int
	durata: timedelta











from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID,uuid4
import json

@dataclass
class Video:
    titulo: str
    descricao: str
    link: str
    id: int = field(default=0)

    _id_counter = 0

    def __post_init__(self):
        if not self.titulo:
            raise ValueError("O campo Titulo não pode ficar em branco!")
        
        if not self.descricao:
            raise ValueError("O campo Descricao não pode ficar em branco!")
        
        if not self.link:
            raise ValueError("O campo Link não pode ficar em branco!")
        
        if self.id == 0:
            Video._id_counter += 1
            self.id = Video._id_counter

            
    def to_dict(self):
        return {
            "id": str(self.id),
            "titulo": self.titulo,
            "descricao": self.descricao,
            "link": self.link
        }
    
#video = Video(
    #titulo="Os Cabeleiras",
    #descricao="Filme bom e barato",
   # link="ainda não sei como colocar"
#)

#print(json.dumps(video.to_dict(), indent=4, ensure_ascii=False))
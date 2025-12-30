# para rodar o arquivo ->  "python -m src.core.videos.infra.video_repository"

from abc import ABC, abstractmethod
from typing import Optional, List
from src.core.videos.domain.videos import Video


class VideoRepositoryInterface(ABC):
    @abstractmethod
    def Cadastrar(self, video: Video) -> Video:
        raise NotImplementedError
    
    @abstractmethod
    def Buscar_video_por_id(self, video_id: int) -> Optional[Video]:
        raise NotImplementedError

    @abstractmethod
    def Listar_todos(self) -> List[Video]:
        raise NotImplementedError

    @abstractmethod
    def Atualizar(self, video_id: int, titulo: Optional[str] = None, 
                  descricao: Optional[str] = None, link: Optional[str] = None) -> Optional[Video]:
        raise NotImplementedError

    @abstractmethod
    def Excluir(self, video_id: int) -> bool:
        raise NotImplementedError
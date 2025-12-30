# para rodar o arquivo -> "python -m src.core.videos.infra.in_memory_video_repository"

from src.core.videos.infra.video_repository import VideoRepositoryInterface
from src.core.videos.domain.videos import Video
from typing import Optional, List
import json


class VideoInMemoryRepository(VideoRepositoryInterface):
    def __init__(self):
        self.videos: List[Video] = []

    def Cadastrar(self, video: Video) -> Video:
        self.videos.append(video)
        return video

    def Buscar_video_por_id(self, video_id: int) -> Optional[Video]:
        for video in self.videos:
            if video.id == video_id:
                return video
        return None

    def Listar_todos(self) -> List[Video]:
        return self.videos

    def Atualizar(self, video_id: int, titulo: Optional[str] = None, 
                  descricao: Optional[str] = None, link: Optional[str] = None) -> Optional[Video]:
        video = self.Buscar_video_por_id(video_id)
        if video:
            if titulo is not None:
                video.titulo = titulo
            if descricao is not None:
                video.descricao = descricao
            if link is not None:
                video.link = link
        return video

    def Excluir(self, video_id: int) -> bool:
        video = self.Buscar_video_por_id(video_id)
        if video:
            self.videos.remove(video)
            return True
        return False
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from src.core.videos.infra.in_memory_video_repository import VideoInMemoryRepository
from src.core.videos.domain.videos import Video

app = FastAPI(title="API de Vídeos")
repo = VideoInMemoryRepository()

# garante que só titulo, descricao e link sejam enviados
class VideoCreate(BaseModel):
    titulo: str
    descricao: str
    link: str

# Para atualizar, todos os campos são opcionais
class VideoUpdate(BaseModel):
    titulo: Optional[str] = None
    descricao: Optional[str] = None
    link: Optional[str] = None

# Define o formato da resposta que a API retorna. Garante que sempre retorne id, titulo, descricao e link
class VideoResponse(BaseModel):
    id: int
    titulo: str
    descricao: str
    link: str


@app.get("/")
def root():
    return {"message": "API de Vídeos - Bem-vindo!"}


@app.post("/videos", response_model=VideoResponse, status_code=201)
def criar_video(video_data: VideoCreate):
    video = Video(
        titulo=video_data.titulo,
        descricao=video_data.descricao,
        link=video_data.link
    )
    video_criado = repo.Cadastrar(video)
    return video_criado.to_dict()


@app.get("/videos", response_model=list[VideoResponse])
def listar_videos():
    videos = repo.Listar_todos()
    return [video.to_dict() for video in videos]


@app.get("/videos/{video_id}", response_model=VideoResponse)
def buscar_video(video_id: int):
    video = repo.Buscar_video_por_id(video_id)
    if not video:
        raise HTTPException(status_code=404, detail="Vídeo não encontrado")
    return video.to_dict()


@app.put("/videos/{video_id}", response_model=VideoResponse)
def atualizar_video(video_id: int, video_data: VideoUpdate):
    video = repo.Atualizar(
        video_id=video_id,
        titulo=video_data.titulo,
        descricao=video_data.descricao,
        link=video_data.link
    )
    if not video:
        raise HTTPException(status_code=404, detail="Vídeo não encontrado")
    return video.to_dict()


@app.delete("/videos/{video_id}", status_code=204)
def excluir_video(video_id: int):
    sucesso = repo.Excluir(video_id)
    if not sucesso:
        raise HTTPException(status_code=404, detail="Vídeo não encontrado")
    return None
import gradio as gr
from TTS.api import TTS

# Carrega o modelo multilíngue XTTS-v2 (com suporte a Português)
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

def clonar_voz(texto, audio_referencia):
    if not texto or audio_referencia is None:
        return None
    
    caminho_saida = "nilbex_voz_gerada.wav"
    
    # Gera o novo áudio imitando a voz de referência
    tts.tts_to_file(
        text=texto,
        speaker_wav=audio_referencia,
        language="pt",
        file_path=caminho_saida
    )
    return caminho_saida

# Cria a interface gráfica no navegador
interface = gr.Interface(
    fn=clonar_voz,
    inputs=[
        gr.Textbox(
            lines=3, 
            label="Texto para fala", 
            placeholder="Digite aqui o texto que você deseja sintetizar..."
        ),
        gr.Audio(
            sources=["upload", "microphone"], 
            type="filepath", 
            label="Áudio de referência (envie um arquivo ou grave pelo microfone)"
        )
    ],
    outputs=gr.Audio(label="Resultado da Voz Clonada - Nilbex AI"),
    title="🎙️ Clonador de Voz Nilbex",
    description="Solução de síntese vocal com Inteligência Artificial desenvolvida pela Nilbex. Envie uma amostra curta de voz (6 a 10 segundos) e digite um texto em português."
)

if __name__ == "__main__":
    interface.launch()

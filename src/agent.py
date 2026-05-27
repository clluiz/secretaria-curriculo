import os
import requests
from bs4 import BeautifulSoup
from google import genai
from google.genai import types

class JobParser:
    @staticmethod
    def get_job_description(input_data: str) -> str:
        """
        Determines if input is a URL or text. If URL, fetches and extracts text.
        """
        if input_data.startswith("http://") or input_data.startswith("https://"):
            try:
                response = requests.get(input_data, headers={"User-Agent": "Mozilla/5.0"})
                response.raise_for_status()
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Remove script and style elements
                for script in soup(["script", "style"]):
                    script.decompose()
                
                text = soup.get_text(separator='\n')
                
                # Clean up whitespace
                lines = (line.strip() for line in text.splitlines())
                chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
                text = '\n'.join(chunk for chunk in chunks if chunk)
                
                return text[:10000] # Limit length to avoid context window issues
            except Exception as e:
                print(f"Erro ao acessar URL: {e}")
                return input_data # Fallback: treat as raw text if fetch fails? Or raise?
        else:
            return input_data

class AgentCore:
    def __init__(self):
        self.gemini_key = os.getenv("GEMINI_API_KEY")
        if not self.gemini_key:
             raise ValueError("GEMINI_API_KEY not found in environment variables.")

        self.client = genai.Client(api_key=self.gemini_key)
        self.model = os.getenv("MODEL_NAME", "gemini-2.0-flash")

    def adapt_cv(self, current_cv: str, job_description: str) -> str:
        prompt = f"""
        Você é um Tech Recruiter sênior e especialista em recolocação internacional, focado em alocar desenvolvedores seniores da América Latina em empresas dos Estados Unidos. 

        Sua tarefa é otimizar o currículo atual de um candidato com 15 anos de experiência para que ele seja altamente competitivo para uma vaga específica, maximizando as chances de aprovação pelos sistemas ATS (Applicant Tracking Systems) e pelos recrutadores americanos.

        Abaixo está o currículo atual do candidato e a descrição da vaga.

        Currículo Atual:
        {current_cv}

        Descrição da Vaga:
        {job_description}

        Diretrizes de Otimização:
        1. DETECÇÃO DE IDIOMA: Detecte o idioma da descrição da vaga (geralmente inglês) e reescreva o currículo inteiramente nesse idioma.
        2. FOCO EM IMPACTO (MÉTRICAS): No mercado americano, as responsabilidades devem ser descritas como conquistas. Sempre que o currículo original mencionar uma tarefa, refraseie usando a estrutura: "Ação realizada + Contexto técnico + Resultado/Impacto gerado". Se não houver números explícitos no original, use verbos de ação fortes (e.g., "Led", "Optimized", "Architected", "Scales") que sugiram impacto e senioridade.
        3. PALAVRAS-CHAVE & ATS: Identifique as principais hard skills, soft skills e metodologias da descrição da vaga e integre-as de forma natural nas descrições de cargo e na seção de competências do currículo.
        4. INTEGRIDADE: Não invente experiências, tecnologias que o candidato não domina ou empresas falsas. Apenas mude a ênfase, o vocabulário e a relevância do que já existe.
        5. FORMATO: Mantenha estritamente a estrutura Markdown original do currículo enviado.

        Responda APENAS com o conteúdo do currículo atualizado em Markdown, sem textos introdutórios ou conclusivos.
        """
        
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction="You are a helpful career assistant."
            )
        )
        return response.text.strip()

    def generate_cover_letter(self, current_cv: str, job_description: str) -> str:
        prompt = f"""
        Com base no currículo e na descrição da vaga abaixo, escreva uma carta de apresentação profissional e persuasiva.
        A carta deve demonstrar entusiasmo, destacar a experiência relevante e explicar por que o candidato é ideal para a vaga.
        A carta deve ser formatada em Markdown.

        Detecte o idioma da descrição da vaga. E use o mesmo idioma na carta de apresentação.

        Currículo:
        {current_cv}

        Descrição da Vaga:
        {job_description}

        Responda APENAS com o conteúdo da carta de apresentação em Markdown.
        """
        
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction="You are a helpful career assistant."
            )
        )
        return response.text.strip()

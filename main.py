import argparse
import os
import sys
from dotenv import load_dotenv
from src.agent import JobParser, AgentCore
from src.pdf_utils import markdown_to_pdf

# Load environment variables
load_dotenv()

def main():
    parser = argparse.ArgumentParser(description="Agente de Candidaturas de Emprego")
    parser.add_argument("--cv", required=True, help="Caminho para o arquivo do currículo em Markdown")
    parser.add_argument("--job_url", help="URL da vaga")
    parser.add_argument("--job_text", help="Texto da descrição da vaga")
    parser.add_argument("--output_dir", default="output", help="Diretório de saída")
    
    args = parser.parse_args()

    # Validate inputs
    if not args.job_url and not args.job_text:
        print("Erro: Você deve fornecer --job_url ou --job_text.")
        sys.exit(1)
        
    if not os.path.exists(args.cv):
        print(f"Erro: Arquivo de currículo não encontrado: {args.cv}")
        sys.exit(1)

    if not os.path.exists(args.output_dir):
        os.makedirs(args.output_dir)

    print("--- Iniciando Agente de Candidaturas ---")

    # 1. Read CV
    with open(args.cv, 'r', encoding='utf-8') as f:
        cv_content = f.read()
    print("Currículo carregado.")

    # 2. Get Job Description
    job_input = args.job_url if args.job_url else args.job_text
    print("Obtendo descrição da vaga...")
    job_description = JobParser.get_job_description(job_input)
    print("Descrição da vaga processada.")

    # 3. Initialize Agent
    agent = AgentCore()

    # 4. Adapt CV
    print("Adaptando currículo com IA...")
    try:
        adapted_cv = agent.adapt_cv(cv_content, job_description)
    except Exception as e:
        print(f"Erro ao adaptar currículo: {e}")
        print("Verifique sua API KEY no arquivo .env")
        sys.exit(1)

    # 5. Generate Cover Letter
    print("Gerando carta de apresentação com IA...")
    try:
        cover_letter = agent.generate_cover_letter(cv_content, job_description)
    except Exception as e:
        print(f"Erro ao gerar carta: {e}")
        sys.exit(1)

    # 6. Save Outputs
    cv_output_path = os.path.join(args.output_dir, "cv_adaptado.pdf")
    letter_output_path = os.path.join(args.output_dir, "carta_apresentacao.pdf")

    markdown_to_pdf(adapted_cv, cv_output_path)
    markdown_to_pdf(cover_letter, letter_output_path)

    print("\n--- Processo Concluído ---")
    print(f"Currículo Adaptado: {cv_output_path}")
    print(f"Carta de Apresentação: {letter_output_path}")

if __name__ == "__main__":
    main()

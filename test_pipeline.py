import unittest
from unittest.mock import MagicMock, patch
import os
import shutil
from src.agent import JobParser, AgentCore
from src.pdf_utils import markdown_to_pdf

class TestAgentPipeline(unittest.TestCase):
    def setUp(self):
        # Create a dummy output directory
        self.output_dir = "test_output"
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def tearDown(self):
        # Cleanup
        if os.path.exists(self.output_dir):
            shutil.rmtree(self.output_dir)

    def test_job_parser_text(self):
        text = "Vaga de Desenvolvedor Python"
        self.assertEqual(JobParser.get_job_description(text), text)

    @patch('src.agent.requests.get')
    def test_job_parser_url(self, mock_get):
        mock_response = MagicMock()
        mock_response.text = "<html><body><p>Descrição da Vaga via URL</p></body></html>"
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        text = JobParser.get_job_description("http://exemplo.com/vaga")
        self.assertIn("Descrição da Vaga via URL", text)

    @patch('src.agent.OpenAI')
    @patch.dict(os.environ, {"OPENAI_API_KEY": "fake-key"})
    def test_agent_core_and_pdf(self, mock_openai):
        # Mock OpenAI response
        mock_client = MagicMock()
        mock_completion = MagicMock()
        mock_completion.choices[0].message.content = "# Currículo Adaptado\n\n- Experiência com Python"
        mock_client.chat.completions.create.return_value = mock_completion
        mock_openai.return_value = mock_client

        agent = AgentCore()
        
        # Test adapt_cv
        cv_text = "# Currículo Original"
        job_text = "Vaga Python"
        adapted = agent.adapt_cv(cv_text, job_text)
        self.assertIn("Currículo Adaptado", adapted)

        # Test PDF generation from this output
        pdf_path = os.path.join(self.output_dir, "test_cv.pdf")
        markdown_to_pdf(adapted, pdf_path)
        self.assertTrue(os.path.exists(pdf_path))
        print(f"PDF de teste gerado em: {pdf_path}")

if __name__ == '__main__':
    unittest.main()

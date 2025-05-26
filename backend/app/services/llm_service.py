import time
from typing import Dict, List, Any, Optional
import openai
from langchain.llms import OpenAI
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage, AIMessage
import logging

from app.core.config import settings
from app.services.document_processor import DocumentProcessor
from app.services.translation_service import TranslationService

logger = logging.getLogger(__name__)

class LLMService:
    def __init__(self):
        self.document_processor = DocumentProcessor()
        self.translation_service = TranslationService()
        
        # Initialize LLM
        if settings.OPENAI_API_KEY:
            openai.api_key = settings.OPENAI_API_KEY
            self.llm = ChatOpenAI(
                model_name="gpt-3.5-turbo",
                temperature=0.1,
                openai_api_key=settings.OPENAI_API_KEY
            )
        else:
            # Fallback to a different model or mock for development
            logger.warning("No OpenAI API key found. Using mock responses.")
            self.llm = None

    async def generate_response(
        self,
        question: str,
        language: str = "en",
        user_type: str = "individual",
        conversation_history: List[Dict[str, str]] = None
    ) -> Dict[str, Any]:
        """Generate a response to user question"""
        
        start_time = time.time()
        
        try:
            # Translate question to English if needed
            original_question = question
            if language != "en":
                question = await self.translation_service.translate_text(question, "en", language)

            # Search for relevant documents
            relevant_docs = self.document_processor.search_similar_content(question, n_results=5)
            
            # Build context from relevant documents
            context = self._build_context(relevant_docs)
            
            # Create system prompt
            system_prompt = self._create_system_prompt(user_type, language)
            
            # Generate response
            if self.llm:
                response = await self._generate_with_llm(
                    question, context, system_prompt, conversation_history
                )
            else:
                response = self._generate_mock_response(question, relevant_docs)
            
            # Translate response back if needed
            if language != "en":
                response = await self.translation_service.translate_text(response, language, "en")
            
            # Calculate confidence score
            confidence_score = self._calculate_confidence_score(relevant_docs)
            
            # Format sources
            sources = self._format_sources(relevant_docs)
            
            end_time = time.time()
            response_time = (end_time - start_time) * 1000  # Convert to milliseconds
            
            return {
                "response": response,
                "sources": sources,
                "confidence_score": confidence_score,
                "response_time": response_time,
                "language": language
            }
            
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            return {
                "response": "I apologize, but I'm experiencing technical difficulties. Please try again later.",
                "sources": [],
                "confidence_score": 0.0,
                "response_time": (time.time() - start_time) * 1000,
                "language": language
            }

    def _build_context(self, relevant_docs: List[Dict[str, Any]]) -> str:
        """Build context from relevant documents"""
        if not relevant_docs:
            return "No specific regulatory documents found for this query."
        
        context = "Based on India's environmental regulations:\n\n"
        for i, doc in enumerate(relevant_docs[:3], 1):  # Use top 3 results
            context += f"{i}. {doc['content'][:500]}...\n\n"
        
        return context

    def _create_system_prompt(self, user_type: str, language: str) -> str:
        """Create system prompt based on user type and language"""
        
        base_prompt = """You are an AI assistant specialized in India's environmental guidelines and regulations. 
        Your role is to provide accurate, helpful information about environmental laws, compliance requirements, 
        and sustainability practices in India.

        Guidelines:
        - Provide accurate information based on official environmental regulations
        - Be clear and concise in your explanations
        - Include specific references to relevant acts or rules when applicable
        - Tailor your response complexity to the user type
        - Always emphasize compliance with current regulations
        - If you're unsure about specific details, recommend consulting official sources
        - Be respectful and professional in tone
        """

        user_type_prompts = {
            "individual": "The user is an individual citizen. Provide practical, easy-to-understand guidance.",
            "business": "The user represents a business. Focus on compliance requirements, permits, and business obligations.",
            "government": "The user is a government official. Provide detailed regulatory information and implementation guidance.",
            "ngo": "The user is from an NGO. Focus on conservation, advocacy, and community engagement aspects.",
            "educational": "The user is from an educational institution. Provide educational content and research-oriented information."
        }
        
        language_note = ""
        if language != "en":
            language_note = f"\nRespond in a clear, professional manner. The response will be translated to {language}."
        
        return base_prompt + "\n" + user_type_prompts.get(user_type, user_type_prompts["individual"]) + language_note

    async def _generate_with_llm(
        self,
        question: str,
        context: str,
        system_prompt: str,
        conversation_history: List[Dict[str, str]] = None
    ) -> str:
        """Generate response using LLM"""
        
        messages = [SystemMessage(content=system_prompt)]
        
        # Add conversation history
        if conversation_history:
            for msg in conversation_history[-6:]:  # Last 6 messages for context
                if msg["role"] == "user":
                    messages.append(HumanMessage(content=msg["content"]))
                elif msg["role"] == "assistant":
                    messages.append(AIMessage(content=msg["content"]))
        
        # Add current question with context
        user_message = f"""Context from environmental regulations:
{context}

Question: {question}

Please provide a comprehensive answer based on the context and your knowledge of Indian environmental regulations."""
        
        messages.append(HumanMessage(content=user_message))
        
        try:
            response = await self.llm.agenerate([messages])
            return response.generations[0][0].text.strip()
        except Exception as e:
            logger.error(f"Error with LLM generation: {e}")
            return self._generate_mock_response(question, [])

    def _generate_mock_response(self, question: str, relevant_docs: List[Dict[str, Any]]) -> str:
        """Generate a mock response for development/testing"""
        
        if not relevant_docs:
            return f"""Thank you for your question about: "{question}"

I understand you're looking for information about India's environmental guidelines. While I'm currently experiencing some technical issues with my knowledge base, I can tell you that India has comprehensive environmental regulations covering:

• Air and Water Pollution Control
• Waste Management (Solid, E-waste, Plastic)
• Wildlife and Forest Protection
• Environmental Impact Assessments
• Biodiversity Conservation

For specific guidance, I recommend:
1. Consulting the Ministry of Environment, Forest and Climate Change (MoEFCC) website
2. Contacting your State Pollution Control Board
3. Reviewing the Environment Protection Act, 1986

Please try your question again in a moment, or contact the relevant authorities for immediate assistance."""

        # Use content from relevant documents
        response = f"""Based on India's environmental regulations regarding "{question}":

{relevant_docs[0]['content'][:300]}...

Key Points:
• This falls under India's environmental protection framework
• Compliance with relevant acts and rules is mandatory
• Consult official sources for complete requirements

For detailed guidance, please refer to:
- Ministry of Environment, Forest and Climate Change (MoEFCC)
- Central Pollution Control Board (CPCB)
- Your State Pollution Control Board

Would you like me to provide information about any specific aspect of this regulation?"""

        return response

    def _calculate_confidence_score(self, relevant_docs: List[Dict[str, Any]]) -> float:
        """Calculate confidence score based on document relevance"""
        if not relevant_docs:
            return 0.0
        
        # Average similarity scores of top documents
        scores = [doc.get('similarity_score', 0) for doc in relevant_docs[:3]]
        return sum(scores) / len(scores) if scores else 0.0

    def _format_sources(self, relevant_docs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Format document sources for response"""
        sources = []
        
        for doc in relevant_docs[:3]:  # Top 3 sources
            metadata = doc.get('metadata', {})
            source = {
                "title": metadata.get('filename', 'Environmental Regulation'),
                "type": "regulation",
                "relevance_score": doc.get('similarity_score', 0),
                "excerpt": doc['content'][:200] + "..." if len(doc['content']) > 200 else doc['content']
            }
            sources.append(source)
        
        return sources

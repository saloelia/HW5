"""
Synthetic data generator for RAG experiments.

Generates realistic fact documents and noise documents for testing
the "lost in the middle" phenomenon in language models.
"""

import random
from typing import List, Dict, Tuple
import json
from pathlib import Path


class DataGenerator:
    """
    Building block for generating synthetic fact documents.

    Input Data:
    - num_facts: int - Number of fact documents to generate
    - seed: int - Random seed for reproducibility

    Output Data:
    - facts: List[Dict] - List of fact documents with metadata

    Setup Data:
    - seed: int (default: 42)
    """

    def __init__(self, seed: int = 42):
        """
        Initialize data generator.

        Args:
            seed: Random seed for reproducibility
        """
        self.seed = seed
        random.seed(seed)
        self._validate_config()

        # Predefined data for fact generation
        self.capitals = [
            ("Paris", "France"),
            ("Berlin", "Germany"),
            ("Tokyo", "Japan"),
            ("London", "United Kingdom"),
            ("Rome", "Italy"),
            ("Madrid", "Spain"),
            ("Beijing", "China"),
            ("Moscow", "Russia"),
            ("Washington D.C.", "United States"),
            ("Ottawa", "Canada"),
            ("Canberra", "Australia"),
            ("Seoul", "South Korea"),
            ("New Delhi", "India"),
            ("Cairo", "Egypt"),
            ("Athens", "Greece"),
            ("Amsterdam", "Netherlands"),
            ("Vienna", "Austria"),
            ("Brussels", "Belgium"),
            ("Stockholm", "Sweden"),
            ("Oslo", "Norway"),
        ]

        self.populations = [
            ("New York", "8.3 million"),
            ("Los Angeles", "3.9 million"),
            ("Chicago", "2.7 million"),
            ("Houston", "2.3 million"),
            ("Tokyo", "13.9 million"),
            ("Mumbai", "20.4 million"),
            ("Shanghai", "24.3 million"),
            ("São Paulo", "12.3 million"),
            ("Mexico City", "9.2 million"),
            ("Cairo", "9.5 million"),
        ]

        self.births = [
            ("Albert Einstein", "1879"),
            ("Marie Curie", "1867"),
            ("Isaac Newton", "1643"),
            ("Charles Darwin", "1809"),
            ("Galileo Galilei", "1564"),
            ("Leonardo da Vinci", "1452"),
            ("Wolfgang Amadeus Mozart", "1756"),
            ("Ludwig van Beethoven", "1770"),
            ("William Shakespeare", "1564"),
            ("Pablo Picasso", "1881"),
        ]

        self.companies = [
            ("Apple", "1976"),
            ("Microsoft", "1975"),
            ("Google", "1998"),
            ("Amazon", "1994"),
            ("Facebook", "2004"),
            ("Tesla", "2003"),
            ("Netflix", "1997"),
            ("IBM", "1911"),
            ("Intel", "1968"),
            ("Adobe", "1982"),
        ]

        self.landmarks = [
            ("Eiffel Tower", "Paris"),
            ("Statue of Liberty", "New York"),
            ("Big Ben", "London"),
            ("Colosseum", "Rome"),
            ("Taj Mahal", "Agra"),
            ("Great Wall", "China"),
            ("Pyramids", "Cairo"),
            ("Sydney Opera House", "Sydney"),
            ("Christ the Redeemer", "Rio de Janeiro"),
            ("Machu Picchu", "Peru"),
        ]

    def _validate_config(self):
        """Validate configuration parameters."""
        if self.seed < 0:
            raise ValueError("Seed must be non-negative")

    def generate_facts(self, num_facts: int) -> List[Dict[str, str]]:
        """
        Generate synthetic fact documents.

        Args:
            num_facts: Number of facts to generate

        Returns:
            List of fact dictionaries with 'text', 'type', 'answer' keys

        Raises:
            ValueError: If num_facts is invalid
        """
        # Input validation
        if num_facts <= 0:
            raise ValueError("num_facts must be positive")
        if num_facts > 100:
            raise ValueError("num_facts must not exceed 100")

        # Reset random state for deterministic generation
        random.seed(self.seed)

        facts = []
        fact_types = ['capital', 'population', 'birth', 'company', 'landmark']

        for i in range(num_facts):
            fact_type = fact_types[i % len(fact_types)]

            if fact_type == 'capital':
                city, country = random.choice(self.capitals)
                text = f"{city} is the capital of {country}."
                answer = city
                question = f"What is the capital of {country}?"

            elif fact_type == 'population':
                city, pop = random.choice(self.populations)
                text = f"The population of {city} is {pop}."
                answer = pop
                question = f"What is the population of {city}?"

            elif fact_type == 'birth':
                person, year = random.choice(self.births)
                text = f"{person} was born in {year}."
                answer = year
                question = f"When was {person} born?"

            elif fact_type == 'company':
                company, year = random.choice(self.companies)
                text = f"{company} was founded in {year}."
                answer = year
                question = f"When was {company} founded?"

            elif fact_type == 'landmark':
                landmark, city = random.choice(self.landmarks)
                text = f"The {landmark} is located in {city}."
                answer = city
                question = f"Where is the {landmark} located?"

            facts.append({
                'id': i,
                'text': text,
                'type': fact_type,
                'question': question,
                'answer': answer,
            })

        return facts

    def generate_noise(self, num_noise: int, length: int = 100) -> List[str]:
        """
        Generate noise documents (irrelevant filler text).

        Args:
            num_noise: Number of noise documents
            length: Approximate word count per document

        Returns:
            List of noise text strings
        """
        # Input validation
        if num_noise < 0:
            raise ValueError("num_noise must be non-negative")
        if length <= 0:
            raise ValueError("length must be positive")

        # Generic filler phrases
        fillers = [
            "The weather today is quite pleasant.",
            "Many people enjoy reading books in their free time.",
            "Technology continues to advance rapidly.",
            "The ocean covers most of Earth's surface.",
            "Music has been an important part of human culture.",
            "Different cultures have unique traditions.",
            "Exercise is beneficial for physical health.",
            "The sky appears blue during the day.",
            "Trees provide oxygen and shade.",
            "Learning new skills takes time and practice.",
            "Animals adapt to their environments.",
            "Water is essential for all life forms.",
            "The sun provides energy for our planet.",
            "Communication has evolved over centuries.",
            "Transportation methods have changed dramatically.",
        ]

        noise_docs = []
        for _ in range(num_noise):
            # Generate random filler text
            num_sentences = length // 10  # Approximate sentences needed
            sentences = [random.choice(fillers) for _ in range(num_sentences)]
            noise_docs.append(" ".join(sentences))

        return noise_docs

    def create_context(self, facts: List[Dict[str, str]], position: str,
                       target_fact_id: int, noise_docs: List[str] = None) -> str:
        """
        Create context with target fact at specified position.

        Args:
            facts: List of fact documents
            position: Position of target fact ('beginning', 'middle', 'end')
            target_fact_id: ID of the target fact
            noise_docs: Optional noise documents to include

        Returns:
            Combined context string
        """
        # Input validation
        valid_positions = ['beginning', 'middle', 'end']
        if position not in valid_positions:
            raise ValueError(f"position must be one of {valid_positions}")

        target_fact = next((f for f in facts if f['id'] == target_fact_id), None)
        if target_fact is None:
            raise ValueError(f"Target fact with id {target_fact_id} not found")

        # Get other facts
        other_facts = [f for f in facts if f['id'] != target_fact_id]

        # Build context based on position
        if position == 'beginning':
            context_items = [target_fact['text']]
            context_items.extend([f['text'] for f in other_facts])
            if noise_docs:
                context_items.extend(noise_docs)

        elif position == 'middle':
            mid_point = len(other_facts) // 2
            context_items = [f['text'] for f in other_facts[:mid_point]]
            context_items.append(target_fact['text'])
            context_items.extend([f['text'] for f in other_facts[mid_point:]])
            if noise_docs:
                # Distribute noise around the fact
                context_items.extend(noise_docs)

        else:  # end
            context_items = [f['text'] for f in other_facts]
            if noise_docs:
                context_items.extend(noise_docs)
            context_items.append(target_fact['text'])

        return "\n".join(context_items)

    def save_to_file(self, facts: List[Dict[str, str]], filepath: str):
        """
        Save facts to JSON file.

        Args:
            facts: List of fact dictionaries
            filepath: Path to output file
        """
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)
        with open(filepath, 'w') as f:
            json.dump(facts, f, indent=2)

from datasets import Dataset
from ragas import evaluate

from ragas.metrics.collections.faithfulness import Faithfulness
from ragas.metrics.collections.answer_relevancy import AnswerRelevancy
from ragas.metrics.collections.context_precision import ContextPrecision
from ragas.metrics.collections.context_recall import ContextRecall

from backend.app.evaluation.sample_eval_data import evaluation_samples
from backend.app.evaluation.ragas_llm import get_ragas_llm


def run_ragas_evaluation():
    dataset = Dataset.from_list(evaluation_samples)

    llm = get_ragas_llm()

    metrics = [
        Faithfulness(llm=llm),
        AnswerRelevancy(llm=llm),
        ContextPrecision(llm=llm),
        ContextRecall(llm=llm),
    ]

    results = evaluate(
        dataset,
        metrics=metrics,
    )

    return results


if __name__ == "__main__":
    scores = run_ragas_evaluation()
    print(scores)

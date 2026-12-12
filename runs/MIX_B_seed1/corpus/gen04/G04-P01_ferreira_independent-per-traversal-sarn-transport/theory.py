def predict(experiment):
    p = 0.056  # fitted per-traversal probability at s=10
    # Expected events per repeat = 1 - (1-p)^m where m is number of kivs
    m = len(experiment['kivs'])
    # This is a simplified probabilistic model
    return {"transport_prob": 1 - (1 - p)**m}

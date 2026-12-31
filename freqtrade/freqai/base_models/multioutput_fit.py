from sklearn.multioutput import _fit_estimator

from freqtrade.freqai.tensorboard import close_lightgbm_callbacks


def fit_estimator_with_cleanup(estimator, X, y, sample_weight=None, **fit_params):
    """Fit inside the worker and close its LightGBM callbacks on every exit path."""
    try:
        return _fit_estimator(estimator, X, y, sample_weight, **fit_params)
    finally:
        close_lightgbm_callbacks(fit_params.get("callbacks") or [])

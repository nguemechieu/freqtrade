import pickle
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from freqtrade.freqai.tensorboard import LightGBMCallback, close_lightgbm_callbacks


pytestmark = pytest.mark.skipif(LightGBMCallback is None, reason="TensorBoard unavailable")


def test_lightgbm_callback_lazy_and_serializable(tmp_path, monkeypatch):
    from freqtrade.freqai.tensorboard import lightgbm_callback

    writer = Mock()
    factory = Mock(return_value=writer)
    monkeypatch.setattr(lightgbm_callback, "TensorboardLogger", factory)
    callback = LightGBMCallback(tmp_path, True)
    callback = pickle.loads(pickle.dumps(callback))  # noqa: S301 (trusted test fixture)
    callback(SimpleNamespace(evaluation_result_list=[], iteration=0))
    factory.assert_not_called()
    callback(
        SimpleNamespace(
            evaluation_result_list=[("valid", "loss", 1.0, False)],
            iteration=1,
            end_iteration=5,
        )
    )
    writer.log_scalar.assert_called_once_with("valid-loss", 1.0, 1)
    close_lightgbm_callbacks([callback])
    close_lightgbm_callbacks([callback])
    writer.close.assert_called_once()


def test_lightgbm_callback_closes_failed_worker_fit(tmp_path, monkeypatch):
    from freqtrade.freqai.base_models import multioutput_fit
    from freqtrade.freqai.tensorboard import lightgbm_callback

    writer = Mock()
    monkeypatch.setattr(lightgbm_callback, "TensorboardLogger", Mock(return_value=writer))
    callback = LightGBMCallback(tmp_path, True)

    def fail(*args, **kwargs):
        kwargs["callbacks"][0](
            SimpleNamespace(
                evaluation_result_list=[("valid", "loss", 1.0, False)],
                iteration=0,
                end_iteration=5,
            )
        )
        raise RuntimeError("fit failed")

    monkeypatch.setattr(multioutput_fit, "_fit_estimator", fail)
    with pytest.raises(RuntimeError, match="fit failed"):
        multioutput_fit.fit_estimator_with_cleanup(None, None, None, callbacks=[callback])
    writer.close.assert_called_once()

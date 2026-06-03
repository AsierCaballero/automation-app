"""Tests for scheduler service."""

import pytest
from unittest.mock import patch, MagicMock, PropertyMock
from datetime import datetime

from app.services.scheduler import SchedulerService, scheduler_service


class TestSchedulerService:
    """Test SchedulerService class."""

    def test_singleton_instance(self):
        """Test scheduler_service is a singleton instance."""
        assert isinstance(scheduler_service, SchedulerService)

    def test_initial_state(self):
        """Test initial state is not running."""
        service = SchedulerService()
        assert service.is_running() is False
        assert service.scheduler is None

    @patch("app.services.scheduler.BackgroundScheduler")
    def test_start(self, mock_scheduler_class):
        """Test starting the scheduler."""
        mock_instance = MagicMock()
        mock_scheduler_class.return_value = mock_instance

        service = SchedulerService()
        service.start()

        assert service.is_running() is True
        mock_scheduler_class.assert_called_once()
        mock_instance.start.assert_called_once()

    @patch("app.services.scheduler.BackgroundScheduler")
    def test_start_idempotent(self, mock_scheduler_class):
        """Test start is idempotent."""
        mock_instance = MagicMock()
        mock_scheduler_class.return_value = mock_instance

        service = SchedulerService()
        service.start()
        service.start()

        assert mock_scheduler_class.call_count == 1
        assert mock_instance.start.call_count == 1

    @patch("app.services.scheduler.BackgroundScheduler")
    def test_stop(self, mock_scheduler_class):
        """Test stopping the scheduler."""
        mock_instance = MagicMock()
        mock_scheduler_class.return_value = mock_instance

        service = SchedulerService()
        service.start()
        service.stop()

        assert service.is_running() is False
        mock_instance.shutdown.assert_called_once_with(wait=False)

    def test_add_job_without_start(self):
        """Test adding job without starting scheduler."""
        service = SchedulerService()
        result = service.add_job("test", lambda: None, "0 * * * *")
        assert result is False

    @patch("app.services.scheduler.BackgroundScheduler")
    def test_add_job_with_valid_cron(self, mock_scheduler_class):
        """Test adding job with valid cron expression."""
        mock_instance = MagicMock()
        mock_scheduler_class.return_value = mock_instance

        service = SchedulerService()
        service.start()

        def dummy():
            pass

        result = service.add_job("test-job", dummy, "*/5 * * * *", timezone="UTC")
        assert result is True
        mock_instance.add_job.assert_called_once()

    @patch("app.services.scheduler.BackgroundScheduler")
    def test_add_job_with_invalid_cron(self, mock_scheduler_class):
        """Test adding job with invalid cron expression."""
        mock_instance = MagicMock()
        mock_scheduler_class.return_value = mock_instance

        service = SchedulerService()
        service.start()

        def dummy():
            pass

        result = service.add_job("test-job", dummy, "invalid-cron")
        assert result is False

    @patch("app.services.scheduler.BackgroundScheduler")
    def test_remove_job(self, mock_scheduler_class):
        """Test removing a scheduled job."""
        mock_instance = MagicMock()
        mock_scheduler_class.return_value = mock_instance

        service = SchedulerService()
        service.start()
        result = service.remove_job("test-job")

        assert result is True
        mock_instance.remove_job.assert_called_once_with("test-job")

    @patch("app.services.scheduler.BackgroundScheduler")
    def test_remove_job_not_found(self, mock_scheduler_class):
        """Test removing nonexistent job."""
        mock_instance = MagicMock()
        mock_instance.remove_job.side_effect = Exception("Job not found")
        mock_scheduler_class.return_value = mock_instance

        service = SchedulerService()
        service.start()
        result = service.remove_job("nonexistent")

        assert result is False

    @patch("app.services.scheduler.BackgroundScheduler")
    def test_get_job(self, mock_scheduler_class):
        """Test getting job details."""
        mock_instance = MagicMock()
        mock_job = MagicMock()
        mock_job.id = "test-job"
        mock_job.next_run_time = datetime(2026, 6, 2, 10, 0, 0)
        mock_job.pending = False
        mock_instance.get_job.return_value = mock_job
        mock_scheduler_class.return_value = mock_instance

        service = SchedulerService()
        service.start()
        result = service.get_job("test-job")

        assert result is not None
        assert result["id"] == "test-job"
        assert "next_run_time" in result
        assert result["pending"] is False

    @patch("app.services.scheduler.BackgroundScheduler")
    def test_get_job_not_found(self, mock_scheduler_class):
        """Test getting nonexistent job."""
        mock_instance = MagicMock()
        mock_instance.get_job.return_value = None
        mock_scheduler_class.return_value = mock_instance

        service = SchedulerService()
        service.start()
        result = service.get_job("nonexistent")

        assert result is None

    @patch("app.services.scheduler.BackgroundScheduler")
    def test_get_all_jobs(self, mock_scheduler_class):
        """Test getting all scheduled jobs."""
        mock_instance = MagicMock()
        mock_instance.get_jobs.return_value = ["job1", "job2"]
        mock_scheduler_class.return_value = mock_instance

        service = SchedulerService()
        service.start()
        jobs = service.get_all_jobs()

        assert len(jobs) == 2

    def test_get_all_jobs_without_start(self):
        """Test getting jobs without starting scheduler."""
        service = SchedulerService()
        jobs = service.get_all_jobs()

        assert jobs == []

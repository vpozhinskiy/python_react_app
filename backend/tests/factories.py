"""
Factory definitions for test data generation.

Uses factory_boy to create realistic test data for models and DTOs.
"""
import factory
from factory.django import DjangoModelFactory
from faker import Faker

from apps.submissions.models import Submission
from apps.submissions.dto import SubmissionDTO, HistoryFilterDTO, HistoryItemDTO

fake = Faker()


class SubmissionFactory(DjangoModelFactory):
    """
    Factory for creating Submission model instances.

    Usage:
        # Create with defaults
        submission = SubmissionFactory()

        # Create with specific values
        submission = SubmissionFactory(
            first_name='John',
            last_name='Doe',
            date=date(2025, 5, 1)
        )

        # Create multiple
        submissions = SubmissionFactory.create_batch(10)
    """
    class Meta:
        model = Submission

    first_name = factory.Faker('first_name')
    last_name = factory.Faker('last_name')
    date = factory.Faker(
        'date_between',
        start_date='-1y',
        end_date='today'
    )


class SubmissionDTOFactory(factory.Factory):
    """
    Factory for creating SubmissionDTO instances (no DB).

    Used for unit tests where we don't need database persistence.
    """
    class Meta:
        model = SubmissionDTO

    first_name = factory.Faker('first_name')
    last_name = factory.Faker('last_name')
    date = factory.Faker(
        'date_between',
        start_date='-1y',
        end_date='today'
    )


class HistoryFilterDTOFactory(factory.Factory):
    """
    Factory for creating HistoryFilterDTO instances.
    """
    class Meta:
        model = HistoryFilterDTO

    date = factory.Faker('date_between', start_date='-1y', end_date='today')
    first_name = None
    last_name = None


class HistoryItemDTOFactory(factory.Factory):
    """
    Factory for creating HistoryItemDTO instances.
    """
    class Meta:
        model = HistoryItemDTO

    id = factory.Sequence(lambda n: n)
    first_name = factory.Faker('first_name')
    last_name = factory.Faker('last_name')
    date = factory.Faker('date_between', start_date='-1y', end_date='today')
    count = factory.Faker('random_int', min=0, max=50)

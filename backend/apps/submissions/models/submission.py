from django.db import models


class Submission(models.Model):
    """
    Domain model for form submissions.

    Represents a user submission with date, first name, and last name.
    Pure data structure without business logic (Clean Architecture principle).
    """
    date = models.DateField(db_index=True, help_text="Submission date")
    first_name = models.CharField(
        max_length=100,
        db_index=True,
        help_text="User's first name (no whitespace allowed)"
    )
    last_name = models.CharField(
        max_length=100,
        db_index=True,
        help_text="User's last name (no whitespace allowed)"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text="Timestamp when the submission was created"
    )

    class Meta:
        db_table = 'submissions'
        ordering = ['-date', 'first_name', 'last_name']
        indexes = [
            # Composite index for filtering and sorting
            models.Index(fields=['date', 'first_name', 'last_name'], name='idx_date_names'),
            # Index for counting queries
            models.Index(fields=['first_name', 'last_name', 'date'], name='idx_names_date'),
        ]
        verbose_name = 'Submission'
        verbose_name_plural = 'Submissions'

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.date}"

    def __repr__(self):
        return f"<Submission(id={self.id}, date={self.date}, name={self.first_name} {self.last_name})>"

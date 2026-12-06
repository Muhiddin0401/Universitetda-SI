namespace LearningCenter.Models;

public class Enrollment
{
    public int Id { get; set; }
    public string UserId { get; set; } = "";
    public int CourseId { get; set; }
    public DateTime EnrolledAt { get; set; } = new DateTime(2025, 1, 1);
    public int ProgressPercent { get; set; } = 0;
    public bool IsCompleted { get; set; } = false;
    public bool IsPaid { get; set; } = false;

    public User? User { get; set; }
    public Course? Course { get; set; }
}
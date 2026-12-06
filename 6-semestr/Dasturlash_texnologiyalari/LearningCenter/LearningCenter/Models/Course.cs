namespace LearningCenter.Models;

public class Course
{
    public int Id { get; set; }
    public string Title { get; set; } = "";
    public string Description { get; set; } = "";
    public string Category { get; set; } = "";
    public decimal Price { get; set; }
    public string? ImageUrl { get; set; }
    public double Rating { get; set; } = 0;
    public int TotalLessons { get; set; }
    public bool IsActive { get; set; } = true;
    public DateTime CreatedAt { get; set; } = new DateTime(2025, 1, 1);
    public ICollection<Enrollment> Enrollments { get; set; } = new List<Enrollment>();
}
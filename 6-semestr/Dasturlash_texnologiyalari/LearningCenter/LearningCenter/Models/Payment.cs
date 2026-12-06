namespace LearningCenter.Models;

public class Payment
{
    public int Id { get; set; }
    public string UserId { get; set; } = "";
    public int CourseId { get; set; }
    public decimal Amount { get; set; }
    public string Status { get; set; } = "Pending";
    public string? TransactionId { get; set; }
    public DateTime PaidAt { get; set; } = new DateTime(2025, 1, 1);

    public User? User { get; set; }
    public Course? Course { get; set; }
}
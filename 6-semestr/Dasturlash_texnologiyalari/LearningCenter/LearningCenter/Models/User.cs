using Microsoft.AspNetCore.Identity;

namespace LearningCenter.Models;

public class User : IdentityUser
{
    public string FullName { get; set; } = "";
    public string? ProfilePhoto { get; set; }
    public DateTime CreatedAt { get; set; } = new DateTime(2025, 1, 1);
    public bool IsActive { get; set; } = true;
    public ICollection<Enrollment> Enrollments { get; set; } = new List<Enrollment>();
}
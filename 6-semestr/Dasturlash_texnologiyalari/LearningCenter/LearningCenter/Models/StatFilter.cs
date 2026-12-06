namespace LearningCenter.Models;

public class StatFilter
{
    public int Year { get; set; } = DateTime.Now.Year;
    public int Month { get; set; } = DateTime.Now.Month;
}
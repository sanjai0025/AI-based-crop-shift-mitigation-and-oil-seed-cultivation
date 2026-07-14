package com.cropshift.model;

import jakarta.persistence.*;
import lombok.Data;
import lombok.NoArgsConstructor;

@Entity
@Table(name = "government_schemes")
@Data
@NoArgsConstructor
public class GovernmentScheme {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String name;
    private String fullName;
    private String description;
    private String amount;
    private String type;
    private String ministry;
    private String eligibility;
    private String deadline;
    private String applicationLink;
    private String icon;
    private boolean active = true;
}

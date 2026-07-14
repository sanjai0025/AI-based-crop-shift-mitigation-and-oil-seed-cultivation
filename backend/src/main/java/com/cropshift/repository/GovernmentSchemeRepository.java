package com.cropshift.repository;

import com.cropshift.model.GovernmentScheme;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface GovernmentSchemeRepository extends JpaRepository<GovernmentScheme, Long> {
    List<GovernmentScheme> findByActiveTrue();
    List<GovernmentScheme> findByType(String type);
}

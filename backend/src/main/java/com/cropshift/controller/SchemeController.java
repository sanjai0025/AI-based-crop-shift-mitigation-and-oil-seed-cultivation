package com.cropshift.controller;

import com.cropshift.model.GovernmentScheme;
import com.cropshift.repository.GovernmentSchemeRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api/schemes")
public class SchemeController {

    @Autowired private GovernmentSchemeRepository schemeRepo;

    @GetMapping
    public ResponseEntity<List<GovernmentScheme>> getAllSchemes() {
        return ResponseEntity.ok(schemeRepo.findByActiveTrue());
    }

    @GetMapping("/type/{type}")
    public ResponseEntity<List<GovernmentScheme>> getByType(@PathVariable String type) {
        return ResponseEntity.ok(schemeRepo.findByType(type));
    }

    @GetMapping("/{id}")
    public ResponseEntity<?> getScheme(@PathVariable Long id) {
        return schemeRepo.findById(id)
            .map(ResponseEntity::ok)
            .orElse(ResponseEntity.notFound().build());
    }
}
